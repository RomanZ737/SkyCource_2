import pathlib
from typing import Any, Sequence

import pytest

from src.abs_classes import DBConnector
from src.plane_data import PlaneInfo


@pytest.fixture
def plane_1() -> "PlaneInfo":
    """
    Фикстура возвращает данные для проверки инициализации класса PlaneInfo
    """
    return PlaneInfo("SWA1030 ", "United States", -90.075, 41.9127, 10972.8, False, 206.69)


@pytest.fixture
def raw_plane_data() -> list:
    """
    Фикстура возвращает данные для проверки инициализации класса PlaneInfo не структурированными данными
    """
    return [
        "abc0e4",
        "SWA1030 ",
        "United States",
        1775201539,
        1775201540,
        -90.075,
        41.9127,
        10972.8,
        False,
        206.69,
        277.87,
        0,
        None,
        11170.92,
        "3164",
        False,
        0,
    ]


@pytest.fixture
def planes_dict() -> dict:
    """
    Фикстура возвращает данные в виде укороченного ответа от API
    """
    return {
        "time": 1775201541,
        "states": [
            [
                "aaf617",
                "SCX290  ",
                "United States",
                1775201540,
                1775201540,
                -119.5366,
                47.5234,
                10058.4,
                False,
                251.7,
                91.87,
                0.33,
                None,
                10020.3,
                None,
                False,
                0,
            ]
        ],
    }


@pytest.fixture
def data_for_plane_sorting() -> dict:
    """
    Фикстура возвращает данные в виде ответа от API
    """
    return {
        "time": 1775201541,
        "states": [
            [
                "aaf617",
                "SCX290  ",
                "United States",
                1775201540,
                1775201540,
                -119.5366,
                47.5234,
                10058.4,
                False,
                251.7,
                91.87,
                0.33,
                None,
                10020.3,
                None,
                False,
                0,
            ],
            [
                "a831b2",
                "QXE2162 ",
                "United States",
                1775201173,
                1775201263,
                -120.5034,
                42.223,
                10972.8,
                False,
                194.52,
                353.93,
                0,
                None,
                11049,
                None,
                False,
                0,
            ],
            [
                "a3560b",
                "DAL1297 ",
                "United States",
                1775201538,
                1775201538,
                -71.0207,
                42.3636,
                10.0,
                True,
                0.06,
                5.62,
                None,
                None,
                10887,
                4,
                None,
                False,
                0,
            ],
            [
                "c07e2c",
                "ACA465  ",
                "Canada",
                1775201373,
                1775201538,
                -79.6154,
                43.6811,
                489.0,
                True,
                0,
                92.81,
                None,
                None,
                10999.1,
                "6226",
                False,
                0,
            ],
            [
                "ab5dd4",
                "UAL217  ",
                "United States",
                1775201540,
                1775201540,
                -76.9766,
                43.1425,
                11590.02,
                False,
                200.64,
                270.44,
                0,
                None,
                11894.82,
                "3501",
                False,
                0,
            ],
        ],
    }


@pytest.fixture
def data_for_json_file_open() -> str:
    """
    Фукстура возвращает выходные данные
    для json_file_open
    """
    return """{"id": 441945886}"""


@pytest.fixture
def temp_file(tmp_path: pathlib.Path) -> Any:

    return tmp_path / "temp_file.json"


@pytest.fixture
def db_connector_abs_class() -> Any:
    """
    Фикстура для тестирования абстрактного класса
    """

    class TestDBConnector(DBConnector):
        def add_data(self, data: Sequence[dict]) -> None:
            pass

        def search(self) -> list[object]:
            return [{"id": 441945886}]

        def del_data(self, plane_object_list: Sequence, call_sign_to_del: str) -> None:
            pass

    return TestDBConnector()
