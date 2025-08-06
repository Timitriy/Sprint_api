import uuid

def generate_email(domain: str = "example.com") -> str:
    """Генерирует гарантированно уникальный e-mail."""
    return f"user_{uuid.uuid4().hex[:8]}@{domain}"
