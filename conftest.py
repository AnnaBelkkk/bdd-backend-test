import pytest
import sqlite3
from faker import Faker
import requests

fake = Faker()
@pytest.fixture(scope='session')
def api_client():
    """REST API клиент"""
    class ApiCclient:
        URL = "https://reqres.in/api"
        def get(self, endpoint):
            return requests.get(f'{self.URL}/{endpoint}')
        def post(self, endpoint, data):
            return requests.post(f'{self.URL}/{endpoint}',json=data)
    return ApiCclient()

@pytest.fixture(scope='function')
def test_db():
    """sqlite бд"""
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE users(
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE,
            role TEXT
        )
    ''')

    users = [
        ('Мелиса', 'melisa@gmail.ru', 'Tester'),
        ('Татьяна', 'tanya@gmail.ru', 'Manager'),
        ('Петр', 'petr@gmail.ru', 'Developer'),
        ('Мария', 'maria@gmail.ru', 'Tester'),
    ]

    cursor.executemany('INSERT INTO users (name, email, role) VALUES (?,?,?)', users)
    conn.commit()

    yield conn
    conn.close()

@pytest.fixture(scope='session')
def graphql_client():
    """GraphQL клиент"""
    from gql import Client
    from gql.transport.requests import RequestsHTTPTransport
    transport = RequestsHTTPTransport(
        url='https://countries.trevorblades.com/',
        verify=True
        )
    return Client(transport=transport)