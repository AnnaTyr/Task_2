import requests

from urls import URL_USER, URL_CREATE_USER, URL_INGREDIENTS


def create_user(email, password, name):
    payload = {
        'email': email,
        'password': password,
        'name': name
    }
    response = requests.post(URL_CREATE_USER, data=payload)
    if response.status_code == 200:
        access_token = response.json()['accessToken']
        refresh_token = response.json()['refreshToken']
        return access_token, refresh_token
    else:
        raise requests.HTTPError("Не удалось создать пользователя")


def delete_user(email, password, name, access_token):
    payload = {
        'email': email,
        'password': password,
        'name': name
    }
    response = requests.delete(f'{URL_USER}', data=payload, headers={'Authorization': access_token})
    if response.status_code != 202:
        raise Exception('Пользователь не был удален')


def get_ingredient_ids_by_type(ingredient_type: str):
    response = requests.get(f'{URL_INGREDIENTS}')
    if response.status_code == 200:
        ids = []
        for i in range(len(response.json()['data'])):
            if response.json()['data'][i]['type'] == ingredient_type:
                ids.append(response.json()['data'][i]['_id'])
        return ids
