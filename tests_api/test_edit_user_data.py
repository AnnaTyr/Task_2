import allure
import pytest
import requests

from urls import URL_USER_DATA
from helpers import generate_random_credentials
from data import ERROR_MESSAGE
from api_methods import create_user

test_email, test_password, test_name = generate_random_credentials()


class TestEditUserData:

    @allure.title('Проверка изменения данных авторизованным пользователем')
    @pytest.mark.parametrize('data_type, value', (['email', test_email], ['name', test_name]))
    def test_edit_user_single_data_authorized(self, new_user, data_type, value):
        _, _, _, access_token, _ = new_user
        payload = {
            data_type: value
        }
        response = requests.patch(f'{URL_USER_DATA}', data=payload, headers={'Authorization': access_token})
        assert response.status_code == 200
        assert response.json()['success'] and response.json()['user'][data_type] == value

    @allure.title('Проверка изменения всех данных авторизованным пользователем')
    def test_edit_user_all_data_authorized(self, new_user):
        email, _, name = generate_random_credentials()
        _, _, _, access_token, _ = new_user
        payload = {
            'email': email,
            'name': name
        }
        response = requests.patch(f'{URL_USER_DATA}', data=payload, headers={'Authorization': access_token})
        assert response.status_code == 200
        assert response.json()['success'] \
               and response.json()['user']['email'] == email \
               and response.json()['user']['name'] == name

    @allure.title('Проверка изменения email на зарегистрированный в системе email')
    def test_edit_email_to_existing_email(self, new_user):
        existing_email, password, name = generate_random_credentials()
        _, _ = create_user(existing_email, password, name)
        _, _, _, access_token, _ = new_user
        payload = {
            'email': existing_email,
        }
        response = requests.patch(f'{URL_USER_DATA}', data=payload, headers={'Authorization': access_token})
        assert response.status_code == 403
        assert not response.json()['success'] \
               and response.json()['message'] == ERROR_MESSAGE['user_email_exists']

    @allure.title('Проверка изменения данных неавторизованным пользователем')
    @pytest.mark.parametrize('data_type, value', (['email', test_email], ['name', test_name]))
    def test_edit_user_data_authorized(self, new_user, data_type, value):
        payload = {
            data_type: value
        }
        response = requests.patch(f'{URL_USER_DATA}', data=payload)
        assert response.status_code == 401
        assert not response.json()['success'] \
               and response.json()['message'] == ERROR_MESSAGE['authorized_only']
