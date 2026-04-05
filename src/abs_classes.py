from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Sequence


class BaseAPIClass(ABC):
    """
    Абстрактный класс для api взаимодействия
    """

    @abstractmethod
    def get_planes(self, country: str) -> Optional[Dict[str, Any]]:
        pass


class DBConnector(ABC):
    """
    Абстрактный класс для взаимодействия с файлами или базами данных
    """

    @abstractmethod
    def add_data(self, data: Sequence) -> None:
        pass

    @abstractmethod
    def search(self) -> Sequence:
        pass

    @abstractmethod
    def del_data(self, plane_object_list: Sequence, call_sign_to_del: str) -> None:
        pass
