import os
import unittest
from unittest.mock import patch

from src.api_connect import APIAdapter


@patch("src.api_connect.requests.get")
def test_get_coordinates(mock_requests_get: unittest.mock.Mock) -> None:
    """
    Тестируем функцию запроса данных по координатам из внешнего API.
    """
    mock_requests_get.return_value.json.return_value = [
        {"boundingbox": ["41.6765597", "83.3362128", "-141.0027500", "-52.3237664"]}
    ]
    api_request = APIAdapter()
    api_request._APIAdapter__get_coordinates("Canada")
    expected = {"lamin": "41.6765597", "lamax": "83.3362128", "lomin": "-141.0027500", "lomax": "-52.3237664"}

    assert api_request._APIAdapter__coordinates == expected

    openstreetmap_url = os.getenv("OPENSTREETMAP_URL")
    headers_nominatim = {
        "User-Agent": "test-app",
    }
    params_nominatim = {
        "country": "Canada",
        "format": "json",
        "limit": 1,
    }

    mock_requests_get.assert_called_with(url=openstreetmap_url, params=params_nominatim, headers=headers_nominatim)


@patch("src.api_connect.requests.get")
def test_get_aeroplanes(mock_requests_get: unittest.mock.Mock) -> None:
    """
    Тестируем функцию запроса данных по самолётам из внешнего API.
    """
    mock_requests_get.return_value.json.return_value = {
        "time": 1775139005,
        "states": [
            [
                "c07d0b",
                "CGVJE   ",
                "Canada",
                1775138842,
                1775138842,
                -74.7246,
                45.4367,
                152.4,
                False,
                45.86,
                183.22,
                0.33,
                None,
                335.28,
                None,
                False,
                0,
            ]
        ],
    }
    coordinates = {"lamin": "41.6765597", "lamax": "83.3362128", "lomin": "-141.0027500", "lomax": "-52.3237664"}
    api_request = APIAdapter()
    api_request._APIAdapter__get_aeroplanes_data(coordinates)
    expected = {
        "time": 1775139005,
        "states": [
            [
                "c07d0b",
                "CGVJE   ",
                "Canada",
                1775138842,
                1775138842,
                -74.7246,
                45.4367,
                152.4,
                False,
                45.86,
                183.22,
                0.33,
                None,
                335.28,
                None,
                False,
                0,
            ]
        ],
    }
    assert api_request._APIAdapter__aeroplanes == expected

    opensky_url = os.getenv("OPENSKY_URL")

    mock_requests_get.assert_called_with(url=opensky_url, params=coordinates)
