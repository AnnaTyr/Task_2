import allure
import requests

from data import ERROR_MESSAGE
from urls import URL_ALL_ORDERS, URL_USER_ORDERS


class TestGetOrders:

    @allure.title("Проверка получения списка всех заказов авторизованным пользователем")
    def test_get_all_orders_authorized_user(self, new_user):
        _, _, _, access_token, _ = new_user
        response = requests.get(f'{URL_ALL_ORDERS}', headers={'Authorization': access_token})
        assert response.status_code == 200
        assert response.json()['success']

    @allure.title("Проверка получения списка всех заказов неавторизованным пользователем")
    def test_get_all_orders_unauthorized_user(self):
        response = requests.get(f'{URL_ALL_ORDERS}')
        assert response.status_code == 200
        assert response.json()['success']

    @allure.title("Проверка получения списка заказов конкретного пользователя авторизованным пользователем")
    def test_get_user_orders_authorized_user(self, new_user):
        _, _, _, access_token, _ = new_user
        response = requests.get(f'{URL_USER_ORDERS}', headers={'Authorization': access_token})
        assert response.status_code == 200
        assert response.json()['success']

    @allure.title("Проверка получения списка заказов конкретного пользователя неавторизованным пользователем")
    def test_get_user_orders_unauthorized_user(self, new_user):
        _, _, _, access_token, _ = new_user
        response = requests.get(f'{URL_USER_ORDERS}')
        assert response.status_code == 401
        assert not response.json()['success'] and response.json()['message'] == ERROR_MESSAGE['authorized_only']