from abc import ABC, abstractmethod


class JobAPI(ABC):  # pragma: no cover
    """API для получения вакансий"""

    @abstractmethod
    def get_vacancies(self, employer_id: int) -> list[dict]:
        pass

    @abstractmethod
    def get_employers(self, search_word: str, area_id: int) -> list[dict]:
        pass
