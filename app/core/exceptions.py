class LuminaException(Exception):
    def __init__(self, message: str):
        self.message = message

class NotFoundError(LuminaException):
    pass

class UnauthorizedError(LuminaException):
    pass

class AlreadyExistsError(LuminaException):
    pass

class BusinessRuleViolationError(LuminaException):
    pass
