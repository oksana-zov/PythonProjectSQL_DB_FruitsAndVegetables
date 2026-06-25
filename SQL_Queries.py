def create_database(name):
    """Запрос на создание базы данных"""
    # Используем проверку, чтобы не создавать базу, если она уже есть
    COMMAND = f"CREATE DATABASE {name};"
    return COMMAND

def create_table_products(name):
    """Запрос на создание таблицы"""
    COMMAND = f"""CREATE TABLE {name}
                (Id INT IDENTITY(1,1) PRIMARY KEY,
                Name NVARCHAR(50) UNIQUE NOT NULL,
                Type NVARCHAR(50) NOT NULL,
                Color NVARCHAR(50),
                Calories INT,
                Description NVARCHAR(255));"""
    return COMMAND


def insert_data(table_name, columns):
    """Запрос на заполнение таблицы"""
    COMMAND = f"""
    INSERT INTO {table_name} {columns} 
    VALUES (?, ?, ?, ?, ?)
    """
    return COMMAND

def get_all_data(table_name):
    """Запрос на вывод данных из БД"""
    COMMAND = f"SELECT * FROM {table_name}"
    return COMMAND