import requests
from typing import Any, Dict
from config import BASE_URL, VERIFY_SSL, DEFAULT_TIMEOUT
from requests_toolbelt import MultipartEncoder


class ApiClient:
    def __init__(self, token: str | None = None):
        self.session = requests.Session()
        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    # ---------- базовый метод ----------
    def _request(
        self,
        method: str,
        endpoint: str,
        *,
        do_raise: bool = True,          
        **kwargs: Dict[str, Any]
    ) -> requests.Response:
        """
        Отправляет запрос и (опционально) вызывает raise_for_status.
        """
        url = f"{BASE_URL}{endpoint}"
        kwargs.setdefault("timeout", DEFAULT_TIMEOUT)
        kwargs.setdefault("verify", VERIFY_SSL)

        resp = self.session.request(method, url, **kwargs)
        if do_raise:
            resp.raise_for_status()
        return resp

    # ---------- эндпоинты ----------
    def register(self, email: str, password: str) -> requests.Response:
        data = {
            "email": email,
            "password": password,
            "submitPassword": password
        }
    
        return self._request("post", "/api/signup", json=data, do_raise=False)

    def login(self, email: str, password: str) -> requests.Response:
        data = {"email": email, "password": password}
        return self._request("post", "/api/signin", json=data)

    def create_ad(self, ad: dict) -> requests.Response:
        return self._request("post", "/api/ads", json=ad)

    def edit_ad(self, ad_id: str, new_data: dict) -> requests.Response:
        return self._request("patch", f"/api/ads/{ad_id}", json=new_data)

    def delete_ad(self, ad_id: str) -> requests.Response:
        return self._request("delete", f"/api/ads/{ad_id}")
    
    def _request(self, method: str, endpoint: str,
                 *, do_raise: bool = True,
                 headers: dict | None = None,
                 **kwargs) -> requests.Response:
        """
        Универсальный запрос; можно передать свои headers.
        """
        url = f"{BASE_URL}{endpoint}"
        kwargs.setdefault("timeout", DEFAULT_TIMEOUT)
        kwargs.setdefault("verify", VERIFY_SSL)

        if headers:
            kwargs.setdefault("headers", {}).update(headers)

        resp = self.session.request(method, url, **kwargs)
        if do_raise:
            resp.raise_for_status()
        return resp

    # ---------- СОЗДАНИЕ ОБЪЯВЛЕНИЯ ----------
    def create_ad(self, ad: dict) -> requests.Response:
        """
        POST /api/create-listing
        Front отправляет multipart/form-data
        """
        m = MultipartEncoder(fields=ad)
        hdrs = {"Content-Type": m.content_type}
        return self._request(
            "post",
            "/api/create-listing",
            data=m,
            headers=hdrs
        )

    # ---------- РЕДАКТИРОВАНИЕ ОБЪЯВЛЕНИЯ ----------
    def edit_ad(self, ad_id: int | str, new_data: dict, *, do_raise: bool = True):
        """
        PATCH /api/update-offer/<ad_id>
        Front отправляет multipart/form-data.
        """
        m = MultipartEncoder(fields=new_data)
        hdrs = {"Content-Type": m.content_type}
        return self._request(
            "patch",
            f"/api/update-offer/{ad_id}",
            data=m,
            headers=hdrs,
            do_raise=do_raise,        
        )
    
    # ---------- УДАЛЕНИЕ ОБЪЯВЛЕНИЯ ----------
    def delete_ad(self, ad_id: int | str, *, do_raise: bool = True):
        """
        DELETE /api/listings/<ad_id>
        Возвращает 200 и JSON: {"message": "Объявление удалено успешно"}
        """
        return self._request(
            "delete",
            f"/api/listings/{ad_id}",
            do_raise=do_raise
        )