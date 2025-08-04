import pytest
import warnings
import urllib3
import uuid

from utils.client import ApiClient
from utils.email_generator import generate_email
from utils.data import REG_PASSWORD, DEFAULT_AD
from utils.client import ApiClient


# ---------- фикстуры уровня session ----------

@pytest.fixture(scope="session")
def email_password():
    """Уникальный e-mail + пароль для всей сессии."""
    return generate_email(), REG_PASSWORD

@pytest.fixture(scope="session")
def api_client():                
    return ApiClient()

@pytest.fixture(scope="session")
def registered_user(api_client, email_password):
    email, password = email_password
    api_client.register(email, password)
    return email, password

@pytest.fixture(scope="session")
def auth_client(registered_user):
    email, password = registered_user
    tmp_client = ApiClient()                         
    login_resp = tmp_client.login(email, password)
    token = login_resp.json()["token"]["access_token"]   
    return ApiClient(token)

# ---------- фикстуры уровня function ----------

@pytest.fixture
def new_ad(auth_client):
    """Создаёт объявление → возвращает (id, client)."""
    resp = auth_client.create_ad(DEFAULT_AD)
    ad_id = resp.json()["_id"]
    yield ad_id, auth_client
    # пост-условие — удаляем объявление
    auth_client.delete_ad(ad_id)

@pytest.fixture(autouse=True, scope="session")
def disable_insecure_request_warning():
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    warnings.filterwarnings("ignore", category=urllib3.exceptions.InsecureRequestWarning)

@pytest.fixture(autouse=True, scope="session")
def suppress_insecure_request_warning():
    """Убираем InsecureRequestWarning от urllib3 во всех тестах."""
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    warnings.filterwarnings(
        "ignore",
        category=urllib3.exceptions.InsecureRequestWarning,
    )

@pytest.fixture
def ad_data():
    return {
        "name":        f"Учебная практика {uuid.uuid4().hex[:4]}",
        "category":    "Авто",
        "condition":   "Новый",
        "city":        "Москва",
        "description": "Тестовое объявление",
        "price":       "1000000",        
    }

@pytest.fixture
def created_ad(auth_client: ApiClient, ad_data):
    """Создаёт объявление → возвращает (id, тело ответа)."""
    resp = auth_client.create_ad(ad_data)
    ad_id = resp.json()["id"]
    yield ad_id, resp.json()
    
@pytest.fixture
def new_ad(auth_client, ad_data):
    """Создаёт объявление и отдаёт (id, владелец-клиент, исходные_данные)."""
    resp = auth_client.create_ad(ad_data)
    ad_id = resp.json()["id"]
    yield ad_id, auth_client, ad_data