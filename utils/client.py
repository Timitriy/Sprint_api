import requests
from typing import Any, Dict, Optional

from requests_toolbelt import MultipartEncoder

from config import BASE_URL, VERIFY_SSL, DEFAULT_TIMEOUT


class ApiClient:
    def __init__(self, token: Optional[str] = None) -> None:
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
        headers: Optional[Dict[str, str]] = None,
        
        **kwargs: Any,
    ) -> requests.Response:
        url = f"{BASE_URL}{endpoint}"
        kwargs.setdefault("timeout", DEFAULT_TIMEOUT)
        kwargs.setdefault("verify", VERIFY_SSL)

        if headers:
            kwargs.setdefault("headers", {}).update(headers)

        resp = self.session.request(method, url, **kwargs)
        if do_raise:
            resp.raise_for_status()
        return resp

    # ---------- auth ----------
    def register(self, email: str, password: str) -> requests.Response:
        data = {"email": email, "password": password, "submitPassword": password}
        return self._request("post", "/api/signup", json=data, do_raise=False)

    def login(self, email: str, password: str) -> requests.Response:
        data = {"email": email, "password": password}
        return self._request("post", "/api/signin", json=data)

    # ---------- ads ----------
    def create_ad(self, ad: Dict[str, Any]) -> requests.Response:
        mp = MultipartEncoder(fields=ad)
        return self._request(
            "post",
            "/api/create-listing",
            data=mp,
            headers={"Content-Type": mp.content_type},
        )

    def edit_ad(
        self,
        ad_id: int | str,
        new_data: Dict[str, Any],
        *,
        do_raise: bool = True,
    ) -> requests.Response:
        mp = MultipartEncoder(fields=new_data)
        return self._request(
            "patch",
            f"/api/update-offer/{ad_id}",
            data=mp,
            headers={"Content-Type": mp.content_type},
            do_raise=do_raise,
        )

    def delete_ad(
        self,
        ad_id: int | str,
        *,
        do_raise: bool = True,
    ) -> requests.Response:
        return self._request("delete", f"/api/listings/{ad_id}", do_raise=do_raise)
