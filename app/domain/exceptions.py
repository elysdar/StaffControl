# app/domain/exceptions.py
class DomainError(Exception):
    """Базовое доменное исключение."""


class NotFoundError(DomainError):
    """Сущность не найдена."""


class InvalidStateError(DomainError):
    """Недопустимый переход состояния."""


class DuplicateError(DomainError):
    """Нарушение уникальности."""


class InsufficientVacationDaysError(DomainError):
    """Недостаточно дней отпуска."""