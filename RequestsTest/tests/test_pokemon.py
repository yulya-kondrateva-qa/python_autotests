import requests
import pytest

URL = "https://api.pokemonbattle.ru/v2"
TOKEN = "e93247f44cedaacdb3a12144b50a1a98"
HEADER = {"Content-Type": "application/json", "trainer_token": TOKEN}
TRAINER_ID = "36789"


def test_status_code():
    response = requests.get(url=f"{URL}/trainers")
    assert response.status_code == 200


def test_line_trainer():
    response_get = requests.get(url=f"{URL}/trainers/36789")
    assert response_get.json()["trainer_name"] == "Юля"
