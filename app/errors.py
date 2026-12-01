class APIError(Exception):
    status_code: int
    detail: str


class PreferencesNotFound(APIError):
    status_code = 404
    detail = "Preferences not found"


class AccessDenied(APIError):
    status_code = 403
    detail = "Forbidden: Access denied"


class PreconditionRequired(APIError):
    status_code = 428
    detail = "Precondition Required: If-Match header is required"


class InvalidIfMatch(APIError):
    status_code = 400
    detail = "If-Match header is not a valid preferences version"


class PreconditionFailed(APIError):
    status_code = 412
    detail = "Precondition Failed: preferences have changed since they were read"
