from typing import Any, Callable

import psycopg2


class DBManager:
    def __init__(self, host: str, db_name: str, user_name: str, password: str) -> None:
        self.host = host
        self.db_name = db_name
        self.user_name = user_name
        self.password = password

    @staticmethod
    def __db_command(func: Callable) -> Any:
        """Декоратор для команд к базе данных"""

        def wrapper(*args: Any, **kwargs: Any) -> None:
            self = args[0]
            conn = psycopg2.connect(host=self.host, database=self.db_name, user=self.user_name, password=self.password)
            with conn.cursor() as cursor:
                if func.__name__ == "add_row":
                    fun_args = func(*args, **kwargs)
                    cursor.execute(fun_args[0], fun_args[1])
                else:
                    cursor.execute(func(*args, **kwargs))
            conn.commit()
            conn.close()

        return wrapper

    def __select(self, command: str) -> list[tuple]:
        """Вывод данных из базы"""

        conn = psycopg2.connect(host=self.host, database=self.db_name, user=self.user_name, password=self.password)
        with conn.cursor() as cursor:
            cursor.execute(command)
            result = cursor.fetchall()
        conn.close()
        return result

    @staticmethod
    def create_db(host: str, db_name: str, user_name: str, password: str) -> None:
        """Создание базы данных"""

        conn = psycopg2.connect(host=host, user=user_name, password=password, dbname="postgres")
        conn.autocommit = True
        with conn.cursor() as cursor:
            cursor.execute("CREATE DATABASE " + db_name)
        conn.commit()
        conn.close()

    @staticmethod
    def drop_db(host: str, db_name: str, user_name: str, password: str) -> None:
        """Удаление базы данных"""

        conn = psycopg2.connect(host=host, user=user_name, password=password, dbname="postgres")
        conn.autocommit = True
        with conn.cursor() as cursor:
            cursor.execute("DROP DATABASE IF EXISTS " + db_name + ";")
        conn.commit()
        conn.close()

    @__db_command
    def create_table(self, table_name: str, parameters: list[dict]) -> str:
        """Создание таблицы в базе данных"""

        result = "CREATE TABLE IF NOT EXISTS " + table_name + " (\n"

        for parameter in parameters:
            result += parameter["name"] + " " + parameter["data_type"]
            if "primary_key" in parameter:
                result += " PRIMARY KEY"
            elif "foreign_key" in parameter:
                result += f" REFERENCES {parameter['foreign_key']}"
            if "not_null" in parameter and parameter["not_null"]:
                result += " NOT NULL"
            result += ",\n"
        result = result[:-2]
        result += ");"

        return result

    @__db_command
    def add_row(self, table_name: str, fields: tuple) -> tuple[str, tuple]:
        """Добавление строки в таблицу базы данных"""

        return "INSERT INTO " + table_name + f" VALUES ({("%s, " * len(fields))[:-2]})", fields

    def get_companies_and_vacancies_count(self) -> list[tuple]:
        """Получает список всех компаний и количество вакансий у каждой компании."""

        return self.__select(
            "SELECT employer_name, count(employer_name) "
            "FROM vacancies LEFT JOIN employers USING(employer_id) "
            "GROUP BY employer_name"
        )

    def get_all_vacancies(self) -> list[tuple]:
        """
        Получает список всех вакансий с указанием
        названия компании,
        названия вакансии и зарплаты
        ссылки на вакансию.
        """

        return self.__select(
            "SELECT employer_name, vacancy_name, salary, vacancy_linq "
            "FROM vacancies LEFT JOIN employers USING(employer_id)"
        )

    def get_avg_salary(self) -> int:
        """Получает среднюю зарплату по вакансиям"""

        return int(self.__select("SELECT AVG(salary) FROM vacancies")[0][0])

    def get_vacancies_with_higher_salary(self) -> list[tuple]:
        """Получает список всех вакансий, у которых зарплата выше средней по всем вакансиям."""
        avg_salary = str(self.get_avg_salary())
        return self.__select(
            "SELECT employer_name, vacancy_name, salary, vacancy_linq "
            "FROM vacancies LEFT JOIN employers USING(employer_id)"
            "WHERE salary > " + avg_salary
        )

    def get_vacancies_with_keyword(self, keyword: str) -> list[tuple]:
        """Получает список всех вакансий, в названии которых содержатся переданные в метод слова."""

        return self.__select(
            "SELECT employer_name, vacancy_name, salary, vacancy_linq "
            "FROM vacancies LEFT JOIN employers USING(employer_id)"
            "WHERE vacancy_name LIKE '%" + keyword + "%'"
        )
