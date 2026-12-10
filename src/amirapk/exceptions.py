class BaleError(Exception):
    """خطای پایه‌ی کتابخانه."""


class APIError(BaleError):
    """خطای برگشتی از API بله."""

    def __init__(self, code: int, description: str):
        self.code = code
        self.description = description
        super().__init__(f"[{code}] {description}")
