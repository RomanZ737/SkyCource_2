import json
import pathlib
from unittest.mock import mock_open, patch

from src.file_interact import DATA_FILE_PATH, JSONConnector
from src.plane_data import PlaneInfo
from src.utils import planes_to_list


def test_json_connector_data_read_wrong_object(data_for_json_file_open: str) -> None:
    """
    Тестируем функцию json_loader. Функция принимает на вход
    путь до JSON-файла и возвращает список словарей с данными
    о финансовых транзакциях. Если файл пустой, содержит не
    список или не найден, функция возвращает пустой список
    """
    mock_open_file = mock_open(read_data=data_for_json_file_open)
    with patch("src.file_interact.open", mock_open_file):
        connector = JSONConnector()
        result = connector._JSONConnector__read_existing_data()
        assert result == []
        # assert str(result) == data_for_json_file_open.replace('"', "'")
        mock_open_file.assert_called_once_with(DATA_FILE_PATH + "data_file.json", "r", encoding="utf-8")


def test_json_connector_add_data(planes_dict: dict, temp_file: pathlib.Path) -> None:
    """
    Тестируем функцию json_loader. Функция принимает на вход
    путь до JSON-файла и возвращает список словарей с данными
    о финансовых транзакциях. Если файл пустой, содержит не
    список или не найден, функция возвращает пустой список
    """
    planes = PlaneInfo.add_planes(planes_dict)
    connector = JSONConnector(str(temp_file))
    data = planes_to_list(planes)
    connector.add_data(data)
    assert temp_file.exists()
    with open(temp_file) as f:
        assert json.load(f) == data
