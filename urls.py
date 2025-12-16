BASE_URL = 'https://stellarburgers.education-services.ru'
API_URL = '/api'
ORDERS_URL = {
    'create': '/orders',
    'get_all': '/orders/all',

}
AUTH_URL = {
    'register': '/auth/register',
    'login': '/auth/login',
    'logout': '/auth/logout',
    'token': '/auth/token',
    'user_data': '/auth/user'
}
INGREDIENTS_URL = '/ingredients'

URL_USER = BASE_URL + API_URL + AUTH_URL['user_data']
URL_CREATE_USER = BASE_URL + API_URL + AUTH_URL['register']
URL_LOGIN_USER = BASE_URL + API_URL + AUTH_URL['login']
URL_USER_DATA = BASE_URL + API_URL + AUTH_URL['user_data']
URL_INGREDIENTS = BASE_URL + API_URL + INGREDIENTS_URL
URL_CREATE_ORDER = BASE_URL + API_URL + ORDERS_URL['create']
URL_ALL_ORDERS = BASE_URL + API_URL + ORDERS_URL['get_all']
URL_USER_ORDERS = BASE_URL + API_URL + ORDERS_URL['create']
