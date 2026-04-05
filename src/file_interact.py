import json
import logging
import os

import pandas as pd
from dotenv import load_dotenv
from mypyc.ir.ops import Sequence

from src.abs_classes import DBConnector
from src.plane_data import PlaneInfo
from src.utils import planes_to_list

# Загрузка переменных из .env-файла
load_dotenv()

# Путь к папке с лог-файлами
LOG_FILE_PATH = os.path.join(os.path.dirname(__file__), "../logs/")

# Путь к папке с файлами данных
DATA_FILE_PATH = os.path.join(os.path.dirname(__file__), "../data/")


logger = logging.getLogger("file_interact")
logger.setLevel(logging.DEBUG)
file_handler = logging.FileHandler(filename=LOG_FILE_PATH + "file_interact.log", mode="w")
file_formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s: - %(message)s")
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


class JSONConnector(DBConnector):
    """
    Класс для взаимодействия с файлами JSON: Добавление, поиск, удаление данных
    """

    def __init__(self, file_name: str = "data_file.json") -> None:
        if os.path.isabs(file_name):
            self.file_path = file_name
        else:
            # Если относительный путь - используем DATA_FILE_PATH
            self.__file_name = file_name
            self.file_path = DATA_FILE_PATH + self.__file_name

        # self.__file_name = file_name
        # self.file_path = DATA_FILE_PATH + self.__file_name

    def add_data(self, data: Sequence) -> None:
        """
        Метод служит для добавления/обновления информации в файле JSON
        """
        logger.info("Записываем данные в JSON файл")

        # Читаем существующие данные
        existing_data = self.__read_existing_data()

        # Преобразуем новые данные в DataFrame
        new_df = pd.DataFrame(data)

        # Если файл пустой, просто записываем новые данные
        if existing_data is None or len(existing_data) == 0:
            new_df.to_json(self.file_path, orient="records")
            logger.info("Записаны новые данные в файл")
            return

        # Преобразуем существующие данные в DataFrame
        existing_df = pd.DataFrame(existing_data)

        # Объединяем данные
        combined_df = pd.concat([existing_df, new_df], ignore_index=True)

        # Удаляем дубликаты по callsign (оставляем последнее значение)
        combined_df = combined_df.drop_duplicates(subset=["callsign"], keep="last")

        # Записываем обновленные данные
        combined_df.to_json(self.file_path, orient="records")
        logger.info(f"Обновлены данные в файле. Всего записей: {len(combined_df)}")

    def __read_existing_data(self) -> list[dict] | None:
        """
        Читаем существующие данные из файла
        """
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except FileNotFoundError:
            logger.warning(f"Файл {self.file_path} не найден.")
            return []
        except json.JSONDecodeError:
            logger.warning(f"Файл {self.file_path} поврежден или пуст. Создается новый.")
            return []
        except Exception as e:
            logger.error(f"Ошибка при чтении файла {self.file_path}: {e}")
            return []

    def search(self) -> Sequence:
        """
        Метод служит для считывания информация из JSON файла и формирования списка
        объектов для последующей обработки
        """
        plane_object_list = []
        json_data = self.__read_existing_data()
        for plane in json_data:
            callsign = plane["callsign"]
            country = plane["country"]
            longitude = plane["longitude"]
            latitude = plane["latitude"]
            baro_alt = plane["baro_alt"]
            is_on_ground = plane["is_on_ground"]
            airspeed = plane["airspeed"]
            plane_object_list.append(
                PlaneInfo(callsign, country, longitude, latitude, baro_alt, is_on_ground, airspeed)
            )
        return plane_object_list

    def del_data(self, plane_object_list: Sequence, call_sign_to_del: str) -> None:
        new_data_aray = []
        plane_found_flag = False

        for plane in plane_object_list:
            if plane.callsign != call_sign_to_del:
                new_data_aray.append(plane)
            else:
                plane_found_flag = True
        if plane_found_flag:
            new_df = pd.DataFrame(planes_to_list(new_data_aray))
            new_df.to_json(self.file_path, orient="records")
            print(f"Данные самолёта с позывным {call_sign_to_del} удалены из архива")
        else:
            print(f"Самолёт с позывным {call_sign_to_del} не найден")
