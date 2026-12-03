from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.mcp.mcp_tools.miles_to_km import router

HTTP_BAD_REQUEST = 400
HTTP_OK = 200
HTTP_UNPROCESSABLE_ENTITY = 422
EXPECTED_KM = 1.609
CONVERSION_TOLERANCE = 0.001

app = FastAPI()
app.include_router(router)

client = TestClient(app)


def test_negative_miles_returns_422():
    response = client.post("/convert-miles-to-kilometers", json={"miles": -1})

    assert response.status_code == HTTP_UNPROCESSABLE_ENTITY


def test_zero_miles_returns_400():
    response = client.post("/convert-miles-to-kilometers", json={"miles": 0})

    assert response.status_code == HTTP_BAD_REQUEST
    assert response.json()["detail"] == "Distance must be greater than zero."


def test_too_large_miles_returns_400():
    response = client.post("/convert-miles-to-kilometers", json={"miles": 100001})

    assert response.status_code == HTTP_BAD_REQUEST
    assert response.json()["detail"] == ("Distance is unrealistically large for this tutorial example.")


def test_valid_miles_returns_200():
    response = client.post("/convert-miles-to-kilometers", json={"miles": 1})

    assert response.status_code == HTTP_OK
    assert abs(response.json()["result"] - EXPECTED_KM) < CONVERSION_TOLERANCE
    assert response.json()["operation"] == "convert_miles_to_kilometers"
