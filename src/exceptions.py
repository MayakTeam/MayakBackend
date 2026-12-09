class AppError(Exception):
    """Базовое исключение приложения."""
    pass

class UsernameTakenError(AppError):
    pass

class UserNotFoundError(AppError):
    pass

class ReportNotFoundError(AppError):
    pass

class CommentNotFoundError(AppError):
    pass

class ForbiddenError(AppError):
    pass