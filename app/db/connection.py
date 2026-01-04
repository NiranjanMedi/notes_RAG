import psycopg2
import os
from psycopg2 import pool
from dotenv import load_dotenv


load_dotenv()

connection_pool = None

def init_connection_pool():
    global connection_pool
    
    connection_pool = psycopg2.pool.SimpleConnectionPool(
        1,
        10,
        host = os.getenv('DB_HOST'),
        database = os.getenv('DB_NAME'),
        user = os.getenv('DB_USER'),
        password = os.getenv('DB_PASSWORD'),
        port = os.getenv('DB_PORT')
    )

    print("Connected to database")

def get_db_connection():
    if not connection_pool:
        raise Exception("Connection pool uninitialised")
    return connection_pool.getconn()

def return_db_connection(conn):
    if connection_pool:
        connection_pool.putconn(conn)

def close_all_connections():
    if connection_pool:
        connection_pool.closeall()