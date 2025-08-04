from utils.email_generator import generate_email
from utils.data import REG_PASSWORD
from utils.client import ApiClient

""" Тесты функциональности «Регистрация пользователя» Эндпоинт: POST /api/signup """

class TestRegistration:
    def test_register_success(self):
        """
        Успешная регистрация нового пользователя
        • ожидаем статус 201
        • в ответе поле user.email совпадает с отправленным e-mail
        • присутствуют id пользователя и access_token
        """
        client = ApiClient()
        email = generate_email()

        resp = client.register(email, REG_PASSWORD)

        assert resp.status_code == 201, resp.text
        body = resp.json()

        assert body["user"]["email"] == email
        assert body["user"]["id"]
        assert body["access_token"]["access_token"]

    def test_register_duplicate_email(self):
        """
        Повторная регистрация тем же e-mail должна вернуть 400
        • статус 400
        • в сообщении об ошибке есть указание, что почта уже используется
        """
        client = ApiClient()
        email = generate_email()

        # первая регистрация проходит успешно
        assert client.register(email, REG_PASSWORD).status_code == 201

        # повторная попытка тем же e-mail
        dup_resp = client.register(email, REG_PASSWORD)

        assert dup_resp.status_code == 400, dup_resp.text
        # сообщение может меняться, поэтому проверяем ключевые слова
        error_msg = dup_resp.json().get("message", "").lower()
        assert "уже" in error_msg and "почт" in error_msg  # «почта уже используется»
