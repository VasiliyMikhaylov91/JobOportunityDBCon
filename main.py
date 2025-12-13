from src.GUI import start
from src.utils import create_db, create_tables, fill_tables

if __name__ == "__main__":
    create_db()
    create_tables()
    fill_tables()
    start()
