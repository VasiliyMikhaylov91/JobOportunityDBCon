import json

import requests

from src.jobAPI import JobAPI


class HeadHunterAPI(JobAPI):
    """Класс для получения данных на HeadHunter"""

    base_url = "https://api.hh.ru/"

    def __hh_request_employers(self, search_word: str, area_id: int) -> dict:  # pragma: no cover
        """Запрос данных о компаниях из api.hh.ru"""

        response = requests.get(
            f"{self.base_url}employers?only_with_vacancies=true&"
            f"area={area_id}&sort_by=by_vacancies_open&"
            "type=company&"
            "per_page=10&"
            f"text={search_word}"
        )
        if response.status_code == 200:
            return dict(json.loads(response.text))
        return dict()

    def __hh_request_vacancies(self, employer_id: int) -> dict:  # pragma: no cover
        """Запрос данных о вакансиях из api.hh.ru"""

        response = requests.get(f"{self.base_url}vacancies?" f"per_page=100&" f"employer_id={employer_id}")
        if response.status_code == 200:
            return dict(json.loads(response.text))
        return dict()

    def get_employers(self, search_word: str, area_id: int) -> list[dict]:
        """Вывод данных о компаниях из api.hh.ru в установленном формате"""

        employers = self.__hh_request_employers(search_word, area_id)["items"]

        if not employers:
            return []

        return [
            {"employer_id": int(x["id"]), "employer_name": x["name"], "employer_linq": x["alternate_url"]}
            for x in employers
        ]

    def get_vacancies(self, employer_id: int) -> list[dict]:
        """Вывод данных о вакансиях из api.hh.ru в установленном формате"""

        vacancies = self.__hh_request_vacancies(employer_id)["items"]

        if not vacancies:
            return []

        return [
            {
                "vacancy_id": int(x["id"]),
                "vacancy_name": x["name"],
                "employer_id": employer_id,
                "salary": (
                    None
                    if not x["salary"]
                    else (
                        int((x["salary"]["from"] + x["salary"]["to"]) / 2)
                        if x["salary"]["from"] and x["salary"]["to"]
                        else int(x["salary"]["from"]) if x["salary"]["from"] else int(x["salary"]["to"])
                    )
                ),
                "vacancy_linq": x["alternate_url"],
            }
            for x in vacancies
        ]
