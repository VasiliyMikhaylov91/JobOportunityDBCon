import os

from dotenv import load_dotenv

from src.dbManager import DBManager
from src.headHunterAPI import HeadHunterAPI

load_dotenv()
host = str(os.getenv("DB_HOST"))
login = str(os.getenv("DB_LOGIN"))
password = str(os.getenv("DB_PASSWORD"))
db_name = str("job")
area_id = 113
search_word = "разработчик"

db_control = DBManager(host, db_name, login, password)


def create_db() -> None:
    """Базы данных для текущего задания"""

    DBManager.drop_db(host, db_name, login, password)
    DBManager.create_db(host, db_name, login, password)


def create_tables() -> None:
    """Создание таблиц необходимых в базе данных"""

    employers_parameters = [
        {"name": "employer_id", "data_type": "INTEGER", "primary_key": True},
        {"name": "employer_name", "data_type": "VARCHAR(100)", "not_null": True},
        {"name": "employer_url", "data_type": "VARCHAR(100)", "not_null": True},
    ]
    db_control.create_table("employers", employers_parameters)
    vacancies_parameters = [
        {"name": "vacancy_id", "data_type": "INTEGER", "primary_key": True},
        {"name": "vacancy_name", "data_type": "VARCHAR(100)", "not_null": True},
        {"name": "employer_id", "data_type": "INTEGER", "foreign_key": "employers(employer_id)"},
        {"name": "salary", "data_type": "INTEGER"},
        {"name": "vacancy_linq", "data_type": "VARCHAR(100)"},
    ]
    db_control.create_table("vacancies", vacancies_parameters)


def fill_tables() -> None:
    """Заполнение таблиц в базе данных из hh.ru"""

    hh = HeadHunterAPI()
    for employer in hh.get_employers(search_word, area_id):
        db_control.add_row(
            "employers", (employer["employer_id"], employer["employer_name"], employer["employer_linq"])
        )
        for vacancy in hh.get_vacancies(employer["employer_id"]):
            db_control.add_row(
                "vacancies",
                (
                    vacancy["vacancy_id"],
                    vacancy["vacancy_name"],
                    vacancy["employer_id"],
                    vacancy["salary"],
                    vacancy["vacancy_linq"],
                ),
            )
