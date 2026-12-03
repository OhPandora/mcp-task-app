from fastapi import HTTPException


class ValidationError(Exception):
    """Shared validation exception for core business logic."""

    def __init__(self, message: str = "Validation error"):
        self.message = message
        super().__init__(message)


class APIException(HTTPException):
    """Custom exception for API errors."""

    def __init__(self, status_code: int, message: str):
        super().__init__(
            status_code=status_code,
            detail=message,
        )
