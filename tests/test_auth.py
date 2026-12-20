from config import ADMIN, USER

BASE_URL = "http://localhost:8080"

def test_admin_login_success(auth_api):
    response = auth_api.login(ADMIN)

    assert response.status_code ==200
    body = response.json()
    assert body["tokenType"] == "Bearer"
    assert "accessToken" in body
    assert body["accessToken"] != ""
    assert body["user"]["email"] == ADMIN["email"]
    assert body["user"]["role"] == "admin"

def test_admin_login_with_wrong_password(auth_api):

    credentials = {
        "email": ADMIN["email"],
        "password": "WrongPassword!"
    }
    response = auth_api.login(credentials)

    assert response.status_code == 401
    assert response.json()["error"]["code"] == "INVALID_CREDENTIALS"
    assert response.json()["error"]["message"] == "Email or password is incorrect"

def test_admin_login_without_password(auth_api):

    credentials = {
        "email": ADMIN["email"],
    }

    response = auth_api.login(credentials)

    assert response.status_code == 400
    error = response.json()["error"]
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"
    assert response.json()["error"]["message"] == "Request validation failed"
    fields = [details["field"] for details in error["details"]]
    assert "password" in fields

def test_user_login_success(auth_api):

    response = auth_api.login(USER)

    assert response.status_code ==200
    body = response.json()
    assert body["tokenType"] == "Bearer"
    assert "accessToken" in body
    assert body["accessToken"] != ""
    assert body["user"]["email"] == USER["email"]
    assert body["user"]["role"] == "user"
