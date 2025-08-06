from utils.email_generator import generate_email
from utils.client import ApiClient


class TestAdEdit:
    def test_edit_ad_success(self, new_ad):
        ad_id, owner_client, original_data = new_ad
        updated_data = {**original_data, "price": "555555"}
        resp = owner_client.edit_ad(ad_id, updated_data)
        assert resp.status_code == 200, resp.text
        assert str(resp.json()["price"]) == updated_data["price"]

    def test_edit_by_other_user_forbidden(self, new_ad, api_client):
        ad_id, _, original_data = new_ad
        email = generate_email()
        pwd = "OtherP@ss1!"
        api_client.register(email, pwd)
        alien_token = api_client.login(email, pwd).json()["token"]["access_token"]
        alien_client = ApiClient(alien_token)
        resp = alien_client.edit_ad(
            ad_id,
            {**original_data, "price": "9999"},
            do_raise=False
        )
        assert resp.status_code in (401, 403), resp.text
