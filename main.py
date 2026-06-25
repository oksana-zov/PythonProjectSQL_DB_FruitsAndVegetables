import pyodbc
import os
from dotenv import load_dotenv

import SQL_Queries

load_dotenv()

DRIVER = os.getenv('MS_SQL_DRIVER').strip("'")
SERVER = os.getenv('MS_SQL_SERVER').strip("'")
PAD_DATABASE = os.getenv('MS_SQL_PAD_DATABASE').strip("'")
DATABASE = os.getenv('MS_SQL_DATABASE').strip("'")
USER = os.getenv('MS_SQL_USER').strip("'")
PASSWORD = os.getenv('MS_SQL_KEY').strip("'")


connection_string = (
    f"DRIVER={{{DRIVER}}};"
    f"SERVER={SERVER};"
    f"DATABASE={PAD_DATABASE};"
    f"UID={USER};"
    f"PWD={PASSWORD};"
    f"TrustServerCertificate=yes;"
)

created_db = DATABASE
conn = pyodbc.connect(connection_string)
conn.autocommit = True

"""# Создание БД
try:
    SQL_Query = SQL_Queries.create_database(created_db)
    conn.execute(SQL_Query)

except pyodbc.ProgrammingError as ex:
    print(ex)
else:
    print(f'Database {created_db} Created')

finally:
    if conn:
        conn.close()"""

"""# Создание таблицы

conn = pyodbc.connect(connection_string)
conn.autocommit = True
cursor = conn.cursor()
active_db_name = "FruitsAndVegetables"
table_name = "Products"

try:
    cursor.execute(f"USE {active_db_name};")
    SQL_QUERY = SQL_Queries.create_table_products(table_name)
    cursor.execute(SQL_QUERY)
except pyodbc.ProgrammingError as ex:
    print(ex)
else:
    print(f"Table {table_name} Created")
finally:
    conn.close()"""

"""# заполнение таблицы

active_db_name = "FruitsAndVegetables"
table_name = "Products"
conn = pyodbc.connect(connection_string.replace(PAD_DATABASE, active_db_name))
conn.autocommit = True
cursor = conn.cursor()

all_data = [
    ('Яблоко', 'Фрукт', 'Красный', 52, 'Популярный фрукт'),
    ('Банан', 'Фрукт', 'Желтый', 89, 'Тропический фрукт'),
    ('Огурец', 'Овощ', 'Зеленый', 15, 'Свежий овощ'),
    ('Помидор', 'Овощ', 'Красный', 18, 'Красный овощ'),
    ('Апельсин', 'Фрукт', 'Оранжевый', 47, 'Цитрусовый'),
    ('Морковь', 'Овощ', 'Оранжевый', 41, 'Корнеплод'),
    ('Клубника', 'Фрукт', 'Красный', 32, 'Сладкая ягода'),
    ('Картофель', 'Овощ', 'Коричневый', 77, 'Основной гарнир'),
    ('Груша', 'Фрукт', 'Зеленый', 57, 'Сочный фрукт'),
    ('Перец', 'Овощ', 'Желтый', 27, 'Сладкий перец')]

try:
    cursor.execute(f"USE {active_db_name};")
    for data in all_data:
        query = SQL_Queries.insert_data(table_name,'(Name, Type, Color, Calories, Description)')
        cursor.execute(query, data)

except pyodbc.ProgrammingError as ex:
    print(f"Ошибка синтаксиса SQL: {ex}")
except pyodbc.IntegrityError as ex:
    print(f"Ошибка уникальности (дубликат): {ex}")
else:
    print(f"Data in {table_name} Inserted")
finally:
    if conn:
        conn.close()"""

# Вывод данных

active_db_name = "FruitsAndVegetables"
table_name = "Products"
conn = pyodbc.connect(connection_string.replace(PAD_DATABASE, active_db_name))
conn.autocommit = True
cursor = conn.cursor()

data_list = []
try:
    SQL_Query = SQL_Queries.get_all_data(table_name)
    cursor.execute(f"USE {active_db_name};")
    result = cursor.execute(SQL_Query)
    columns = [desc[0] for desc in cursor.description]

except pyodbc.ProgrammingError as ex:
    print(ex)
else:
    for i in range(10):
        row = result.fetchone()
        if not row:
            break
        columns = [desc[0] for desc in cursor.description]
        row_dict = dict(zip(columns, row))
        data_list.append(row_dict)
        print(row_dict)

finally:
    if conn:
        conn.close()