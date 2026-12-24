from pathlib import Path

import jsonschema
import yaml

SPEC_FILE = (
    Path(__file__).resolve().parent.parent / "contracts" / "openapi.yaml"
)
SPEC = yaml.safe_load(SPEC_FILE.read_text(encoding="utf-8"))


def _resolve(item):
    """Заменяет {"$ref": "#/components/..."} на сам объект."""
    while "$ref" in item:
        target = SPEC
        for part in item["$ref"].removeprefix("#/").split("/"):
            target = target[part]
        item = target
    return item


def assert_matches_openapi(response, path, method):
    """path — путь КАК В СПЕЦИФИКАЦИИ, например "/api/bookings/{id}"."""
    where = f"{method.upper()} {path} -> {response.status_code}"
    responses = SPEC["paths"][path][method.lower()]["responses"]

    # 1. Такой код ответа вообще описан в контракте?
    status = str(response.status_code)
    assert status in responses, (
        f"{where}: status is not documented. Documented: {list(responses)}"
    )
    content = _resolve(responses[status]).get("content")

    # 2. Тело не описано (например, 204) — значит, его не должно быть
    if not content:
        assert response.content == b"", (
            f"{where}: body must be empty, got {response.text!r}"
        )
        return

    # 3. Формат ответа (Content-Type) такой, как описан?
    content_type = response.headers.get("Content-Type", "").split(";")[0]
    assert content_type in content, (
        f"{where}: Content-Type {content_type!r}. Documented: {list(content)}"
    )
    if content_type != "application/json":
        return

    # 4. JSON-тело соответствует схеме из контракта?
    schema = {
        **content["application/json"]["schema"],
        "components": SPEC["components"],
    }
    jsonschema.validate(
        instance=response.json(),
        schema=schema,
        format_checker=jsonschema.FormatChecker(),
    )