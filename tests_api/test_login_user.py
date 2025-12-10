import allure
import pytest
import requests

from urls import URL_LOGIN_USER
from helpers import generate_random_credentials
from data import ERROR_MESSAGE


class TestLoginUser:

    @allure.title('Проверка авторизации зарегистрированным в системе пользователем')
    def test_login_registered_user(self, new_user):
        email, password, name, _, _ = new_user
        payload = {
            'email': email,
            'password': password,
            'name': name
        }
        response = requests.post(f'{URL_LOGIN_USER}', data=payload)
        assert response.status_code == 200
        assert response.json()['success'] \
               and response.json()['user']['email'] == email \
               and response.json()['user']['name'] == name \
               and response.json()['accessToken'] \
               and response.json()['refreshToken']

    @allure.title('Проверка авторизации не зарегистрированным в системе пользователем')
    def test_login_unregistered_user(self):
        email, password, _ = generate_random_credentials()
        payload = {
            'email': email,
            'password': password
        }
        response = requests.post(f'{URL_LOGIN_USER}', data=payload)
        assert response.status_code == 401
        assert not response.json()['success']\
               and response.json()['message'] == ERROR_MESSAGE['invalid_credentials']

    @allure.title('Проверка авторизации без обязательного поля')
    @pytest.mark.parametrize('required_field', ('email', 'password'))
    def test_login_required_field(self, new_user, required_field):
        email, password, name, _, _ = new_user
        payload = {
            'email': email,
            'password': password,
            'name': name
        }
        payload.pop(required_field)
        response = requests.post(f'{URL_LOGIN_USER}', data=payload)
        assert response.status_code == 401
        assert not response.json()['success']\
               and response.json()['message'] == ERROR_MESSAGE['invalid_credentials']
