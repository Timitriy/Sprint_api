from utils.client import ApiClient

"""Тесты функциональности «Авторизация пользователя».
Проверяем успешный вход ранее зарегистрированного юзера."""
class TestAuth:
    def test_auth_success(self, registered_user, api_client: ApiClient):
        """ Логинимся под ранее созданным e-mail.
        Ожидаем:
          • статус 201
          • в user.email тот же адрес
          • access_token присутствует"""
        email, password = registered_user

        resp = api_client.login(email, password)

        assert resp.status_code == 201, resp.text       
        body = resp.json()

        assert body["user"]["email"] == email
        assert body["token"]["access_token"]
