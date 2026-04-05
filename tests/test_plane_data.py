from typing import Any

import pytest
from _pytest.capture import CaptureFixture

from src.file_interact import JSONConnector
from src.plane_data import PlaneInfo


def test_plane_info_object(plane_1: PlaneInfo) -> None:
    assert plane_1.callsign == "SWA1030"
    assert plane_1.country == "United States"
    assert plane_1.longitude == -90.075
    assert plane_1.latitude == 41.9127
    assert plane_1.baro_alt == 10972.8
    assert plane_1.airspeed == 206.69


def test_new_plane_method(raw_plane_data: list, plane_1: PlaneInfo) -> None:
    new_plane = PlaneInfo.new_plane(raw_plane_data)
    assert new_plane.callsign == plane_1.callsign
    assert new_plane.country == plane_1.country
    assert new_plane.longitude == plane_1.longitude
    assert new_plane.latitude == plane_1.latitude
    assert new_plane.baro_alt == plane_1.baro_alt
    assert new_plane.airspeed == plane_1.airspeed


def test_str_plane_info(plane_1: PlaneInfo, capsys: CaptureFixture) -> None:
    """
    Тестируем функцию текстового преобразования обекта класса PlaneInfo
    """
    print(plane_1)
    message = capsys.readouterr()
    assert message.out.strip() == (
        "----------------------------------------\nПозывной: SWA1030\nСтрана Регистрации: "
        "United States\nВысота: 36000 ft.\nСкорость: 402 kt."
    )


def test_add_planes_method(planes_dict: dict) -> None:
    """
    Тестируем метод add_planes - добавление данных класса PlaneInfo
    """
    PlaneInfo.add_planes(planes_dict)
    assert PlaneInfo.planes_array[0].baro_alt == 10058.4


def test_plane_comparator(data_for_plane_sorting: dict[Any, Any]) -> None:
    """
    Тестируем функции сравнения данных самолётов между собой
    """
    PlaneInfo.planes_array = []
    json_connect = JSONConnector()
    planes = PlaneInfo.add_planes(data_for_plane_sorting)
    assert not (planes[0] == planes[1])
    assert not (planes[0] > planes[1])
    assert (planes[0] < planes[1])
    with pytest.raises(TypeError):
        _ = planes[2] < json_connect
    with pytest.raises(TypeError):
        _ = planes[2] == json_connect
