"""Тесты функциональности «Создание объявления»."""

class TestAdCreate:
     def test_create_ad_success(self, auth_client, ad_data):
        resp = auth_client.create_ad(ad_data)
        assert resp.status_code == 201, resp.text
        body = resp.json()

        for key, expected in ad_data.items():
            assert str(body[key]) == str(expected)
        assert body["id"]        # сервер выдал id