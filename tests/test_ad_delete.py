"""Тесты функциональности «Удаление объявления»."""

class TestAdDelete:
    def test_delete_ad_success(self, new_ad):
        """владелец удаляет своё объявление:
          • статус 200
          • тело ответа содержит 'удалено успешно'
          """
        ad_id, owner_client, _ = new_ad

        resp = owner_client.delete_ad(ad_id)
        assert resp.status_code == 200, resp.text

        msg = resp.json().get("message", "").lower()
        assert "удалено" in msg and "успешно" in msg
