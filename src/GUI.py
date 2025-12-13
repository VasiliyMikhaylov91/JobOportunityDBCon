from src.dbManager import DBManager
from src.utils import db_name, host, login, password

user_db_command = DBManager(host, db_name, login, password)


def show_companies() -> None:
    """Вывод компаний в консоль"""

    print("Название компании\tКоличество вакансий")
    companies = user_db_command.get_companies_and_vacancies_count()
    for company in companies:
        print(company[0], "\t", company[1])


def show_avg_salary() -> None:
    """Вывод средней зарплаты в консоль"""

    print(int(user_db_command.get_avg_salary()))


def show_vacancies() -> None:
    """Вывод вакансий в консоль"""

    show_table(user_db_command.get_all_vacancies())


def show_high_vacancies() -> None:
    show_table(user_db_command.get_vacancies_with_higher_salary())


def show_vacancies_with_word(search_word: str) -> None:
    show_table(user_db_command.get_vacancies_with_keyword(search_word))


def show_table(data: list[tuple]) -> None:
    """Вывод таблицы вакансий"""

    print("Название компании\tНазвание вакансии\tЗарплата\tСсылка")
    for row in data:
        print(row[0], "\t", row[1], "\t", row[2], "\t", row[3])


def start() -> None:
    """Взаимодействие с пользователем"""

    print("Выберите действие")
    print("1 - Показать количество вакансий в компаниях")
    print("2 - Вычислить среднюю зарплату по вакансиям")
    print("3 - Показать все вакансии")
    print("4 - Показать вакансии с зарплатой выше средней")
    print("5 - Показать вакансии с указанным словом в названии")
    user_choice = int(input("Ввод -> "))
    match user_choice:
        case 1:
            show_companies()
        case 2:
            show_avg_salary()
        case 3:
            show_vacancies()
        case 4:
            show_high_vacancies()
        case 5:
            show_vacancies_with_word(search_word=input("Введите слово для поиска -> "))
