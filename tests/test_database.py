from pytest_bdd import scenarios, given, when, then, parsers
import pytest

scenarios('../features/db_sql.feature')

@pytest.fixture
def result():
    return []

@given('подключение к тестовой бд')
def connect_db(test_db):
    return test_db

@when('выполняется запрос с подзапросом и группировкой', target_fixture='result')
def execute_query(test_db):
    cursor = test_db.cursor()
    query = '''
        SELECT role FROM users 
        WHERE LENGTH(name) > 3 
        GROUP BY role 
        HAVING COUNT(*) > 1
    '''
    cursor.execute(query)
    return cursor.fetchall()

@then(parsers.parse('количество результатов {count}'))
def check_result(result, count):
    assert len(result) == int(count)