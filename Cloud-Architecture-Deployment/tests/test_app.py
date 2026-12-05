from app import app


def test_homepage_returns_ok():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"My First Cloud Deployment" in response.data


def test_health_returns_healthy_json():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {
        "status": "healthy",
        "service": "cloud-architecture-demo",
    }


def test_health_content_type_is_json():
    response = app.test_client().get("/health")
    assert response.mimetype == "application/json"
