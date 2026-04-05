from unittest.mock import patch

from src.plane_data import PlaneInfo
from src.utils import filter_planes_by_country, sort_by_altitude, sort_by_speed, user_dialog


def test_data_sorting_by_airspeed(data_for_plane_sorting: dict) -> None:
    """
    Тестируем метод сортировки данных самолётов по скорости
    """
    planes = PlaneInfo.add_planes(data_for_plane_sorting)
    sorted_array = sort_by_speed(planes)
    assert sorted_array[0].airspeed == 251.7
    assert sorted_array[2].airspeed == 200.64
    assert sorted_array[4].airspeed == 194.52


def test_data_sorting_by_altitude(data_for_plane_sorting: dict) -> None:
    """
    Тестируем метод сортировки данных самолётов по высоте
    """
    PlaneInfo.planes_array = []
    planes = PlaneInfo.add_planes(data_for_plane_sorting)
    sorted_array = sort_by_altitude(planes)
    assert sorted_array[0].baro_alt == 11590.02
    assert sorted_array[1].baro_alt == 10972.8


def test_filter_planes_by_country(data_for_plane_sorting: dict) -> None:
    """
    Тестируем функцию фильтрации самолётов по стране регистрации
    """
    PlaneInfo.planes_array = []
    planes = PlaneInfo.add_planes(data_for_plane_sorting)
    filtered_array = filter_planes_by_country(planes, ["United States"])
    print("FILTERED: ", filtered_array)
    assert filtered_array[0].country == "United States"
    assert filtered_array[1].country == "United States"
    assert filtered_array[2].country == "United States"
    assert filtered_array[3].country == "United States"


def test_user_dialog() -> None:
    """Тест функции user_dialog"""
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["Canada", "5", "USA,Russia", "1"]

        result = user_dialog(1)  # Убедитесь, что функция импортирована

        expected = {"country": "Canada", "top_n": 5, "filter_countries": ["USA", "Russia"], "user_sort_condition": 1}

        assert result == expected
        assert mock_input.call_count == 4


def test_user_dialog_2() -> None:
    """Тест с обработкой исключения при некорректном вводе"""
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["Canada", "invalid", "USA,Russia", "1"]

        result = user_dialog(1)

        expected = {"country": "Canada", "top_n": 999, "filter_countries": ["USA", "Russia"], "user_sort_condition": 1}

        assert result == expected
