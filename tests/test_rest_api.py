from pytest_bdd import scenarios, given, when, then, parsers
import pytest
import requests

scenarios('../features/api_rest.feature')

@pytest.fixture
def response():
    return None

@given(parsers.parse('я отправляю пользователя "{name}" с должностью "{job}"'), target_fixture='response')
def post_user(api_client, name, job):
    return api_client.post('users', {'name': name, 'job': job})

@when('я получу список пользователей', target_fixture='response')
def get_users_list(api_client):
    return api_client.get('users')

@then(parsers.parse('статус ответа {status}'))
def check_status(response, status):
    assert response.status_code == int(status)

@then(parsers.parse('ответ содержит "{text}"'))
def check_content(response, text):
    assert text in response.json()['data']

@then(parsers.parse('число пользователей превышает {count}'))
def check_users_count(response, count):
    assert response.json()['total'] > int(count)


@then(parsers.parse('ответное сообщение содержит "{message}"'))
def check_error_message(response, message):
    assert message.lower() in response.text.lower()