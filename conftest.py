import pytest

from helpers import generate_random_credentials
from api_methods import create_user, delete_user


@pytest.fixture(scope='class')
def new_user():
    email, password, name = generate_random_credentials()
    access_token, refresh_token = create_user(email, password, name)

    yield email, password, name, access_token, refresh_token

    delete_user(email, password, name, access_token)
