from abc import ABC, abstractmethod
from typing import List, Dict, Any

class IDataRepository(ABC):
    @abstractmethod
    def read_raw_data_from_csv(self, file_path: str) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def save_entities(self, entities: List[Any]) -> None:
        pass

    @abstractmethod
    def get_all_specializations(self) -> List[Any]:
        pass

    @abstractmethod
    def clear_database(self) -> None:
        pass

    @abstractmethod
    def get_specialization_by_id(self, spec_id: int) -> Any:
        pass

    @abstractmethod
    def add_specialization(self, title: str, rating: float) -> None:
        pass

    @abstractmethod
    def update_specialization(self, spec_id: int, title: str, rating: float) -> None:
        pass

    @abstractmethod
    def delete_specialization(self, spec_id: int) -> None:
        pass