from pytest_bdd import scenarios, given, when, then, parsers
import pytest
from gql import gql

scenarios('../features/graphql.feature')

@pytest.fixture
def result():
    return {}

@when('я запрашиваю страны через GraphQL', target_fixture='result')
def query_countries(graphql_client):
    query = gql('''
        query {
            countries {
                code
            }
        }
    ''')
    return graphql_client.execute(query)

@when(parsers.parse('я запрашиваю страну с кодом "{code}"'), target_fixture='result')
def query_country(graphql_client, code):
    query = gql('''
        query Country($code: String!) {
            country(code: $code) {
                name
            }
        }
    ''')
    return graphql_client.execute(query, variable_values={'code': code})

@then(parsers.parse('количество стран превышает {count}'))
def check_countries_count(result, count):
    assert len(result['countries']) > int(count)

@then(parsers.parse('первый код страны "{code}"'))
def check_first_country(result, code):
    assert result['countries'][0]['code'] == code

@then(parsers.parse('название страны содержит "{text}"'))
def check_country_name(result, text):
    assert text in result['country']['name']