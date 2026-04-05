import logging
import os
import re
from typing import Mapping, Union

from src.plane_data import PlaneInfo

LOG_FILE_PATH = os.path.join(os.path.dirname(__file__), "../logs/")
logger = logging.getLogger("utils")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler(filename=LOG_FILE_PATH + "utils.log", mode="w")
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s: - %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


def filter_planes_by_country(planed_list: list["PlaneInfo"], search_countries: list[str]) -> list["PlaneInfo"]:
    """
    Осуществляет фильтрацию списка объектов самолётов по заданным странам
    """
    results = []
    patern_str = "|".join(item.replace(r"^ ", "") for item in search_countries)

    for plane in planed_list:
        try:
            pattern = re.compile(patern_str, flags=re.IGNORECASE)
            if re.findall(pattern, plane.country):
                results.append(plane)
        except KeyError as e:
            logger.error(f"Ошибка данных {e}")
            pass
        except TypeError as e:
            logger.error(f"Ошибка данных {e}\n" f"Строка: {plane}")
            pass

    return results


def sort_by_speed(plane_list: list["PlaneInfo"], reverse: bool = True) -> list["PlaneInfo"]:
    """
    Сортирует список с данными по самолётам по скорости, по убыванию или возрастанию, выдаёт TOP заданных самолётов
    """
    sorted_list = sorted(plane_list, key=lambda item: item.airspeed, reverse=reverse)

    return sorted_list


def sort_by_altitude(plane_list: list["PlaneInfo"], reverse: bool = True, top_n: int = 5) -> list["PlaneInfo"]:
    """
    Сортирует список с данными по самолётам по скорости, по убыванию или возрастанию, выдаёт TOP заданных самолётов
    """
    sorted_list = sorted(plane_list, key=lambda item: item.baro_alt, reverse=reverse)

    return sorted_list


def planes_to_list(planes_dict: list["PlaneInfo"]) -> list:
    """Метод преобразует список объектов в список словарей с данными по самолётам"""
    planes_list = []
    for plane in planes_dict:
        planes_list.append(
            {
                "callsign": plane.callsign,
                "country": plane.country,
                "longitude": plane.longitude,
                "latitude": plane.latitude,
                "baro_alt": plane.baro_alt,
                "is_on_ground": plane.is_on_ground,
                "airspeed": plane.airspeed,
            }
        )
    return planes_list


def user_dialog(menu_num: int) -> Mapping[str, Union[str, int, list[str]]]:
    """
    Диалог с пользователем, на предмет заданных характеристик сортировки
    """
    user_choice = {}
    if menu_num == 1:
        user_choice["country"] = input("Введите название страны: ")
    try:
        user_choice["top_n"] = int(input("Введите количество самолётов для вывода в топ N: "))
    except ValueError:
        user_choice["top_n"] = 999
    user_choice["filter_countries"] = input(
        "Через запятую введите названия стран для фильтрации " "по стране регистрации: "
    ).split(",")
    print("Выберите по какому параметру отсортировать список самолётов: " "\n1. По скорости\n2. По высоте")
    try:
        user_choice["user_sort_condition"] = int(input("Пользователь: "))
    except ValueError:
        user_choice["user_sort_condition"] = 2

    return user_choice
