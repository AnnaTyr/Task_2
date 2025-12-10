import allure
import pytest
import requests
import random

from data import ERROR_MESSAGE
from api_methods import get_ingredient_ids_by_type
from urls import URL_CREATE_ORDER


class TestCreateOrder:

    @pytest.mark.parametrize('ingredient_type', ('bun', 'sauce', 'main'))
    @allure.title("Проверка создания заказа авторизованным пользователем")
    def test_create_order_authorized_user(self, new_user, ingredient_type):
        _, _, _, access_token, _ = new_user
        ingredient_ids = get_ingredient_ids_by_type(ingredient_type)
        payload = {
            "ingredients": random.choice(ingredient_ids)
        }
        response = requests.post(f'{URL_CREATE_ORDER}', data=payload, headers={'Authorization': access_token})
        assert response.status_code == 200
        assert response.json()['success']\
               and response.json()['name'] \
               and response.json()['order']['number']

    @pytest.mark.parametrize('ingredient_type', ('bun', 'sauce', 'main'))
    @allure.title("Проверка создания заказа неавторизованным пользователем")
    def test_create_order_unauthorized_user(self, ingredient_type):
        ingredient_ids = get_ingredient_ids_by_type(ingredient_type)
        payload = {
            "ingredients": random.choice(ingredient_ids)
        }
        response = requests.post(f'{URL_CREATE_ORDER}', data=payload)
        assert response.status_code == 200
        assert response.json()['success']\
               and response.json()['name'] \
               and response.json()['order']['number']

    @allure.title("Проверка создания заказа без ингредиента")
    def test_create_order_without_ingredients(self):
        response = requests.post(f'{URL_CREATE_ORDER}', data={})
        assert response.status_code == 400
        assert not response.json()['success'] \
               and response.json()['message'] == ERROR_MESSAGE['id_required']

    @allure.title("Проверка создания заказа c невалидным хешем")
    def test_create_order_invalid_ingredients(self):
        payload = {
            "ingredients": '1234'
        }
        response = requests.post(f'{URL_CREATE_ORDER}', data=payload)
        assert response.reason == ERROR_MESSAGE['server_error'] \
               and response.status_code == 500
