import allure
import pytest
import requests

from urls import URL_CREATE_USER
from helpers import generate_random_credentials
from data import ERROR_MESSAGE


class TestCreateUser:

    @allure.title('Проверка создания нового пользователя')
    def test_create_new_user(self):
        email, password, name = generate_random_credentials()
        payload = {
            'email': email,
            'password': password,
            'name': name
        }
        response = requests.post(f'{URL_CREATE_USER}', data=payload)
        assert response.status_code == 200
        assert response.json()['success'] \
               and response.json()['user']['email'] == email \
               and response.json()['user']['name'] == name \
               and response.json()['accessToken'] \
               and response.json()['refreshToken']

    @allure.title('Проверка создания дубликата пользователя')
    def test_create_existing_user(self, new_user):
        email, password, name, _, _ = new_user
        payload = {
            'email': email,
            'password': password,
            'name': name
        }
        response = requests.post(f'{URL_CREATE_USER}', data=payload)
        assert response.status_code == 403
        assert not response.json()['success'] \
               and response.json()['message'] == ERROR_MESSAGE['already_exists']

    @allure.title('Проверка создания пользователя без обязательного поля')
    @pytest.mark.parametrize('required_field', ('email', 'password', 'name'))
    def test_create_user_without_required_field(self, required_field):
        email, password, name = generate_random_credentials()
        payload = {
            'email': email,
            'password': password,
            'name': name
        }
        payload.pop(required_field)
        response = requests.post(f'{URL_CREATE_USER}', data=payload)
        assert response.status_code == 403
        assert not response.json()['success'] \
               and response.json()['message'] == ERROR_MESSAGE['required_field']
