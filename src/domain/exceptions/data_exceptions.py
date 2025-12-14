class DataException(Exception):
    pass


class CattleNotFoundException(DataException):
    pass


class EventNotFoundException(DataException):
    pass


class InvalidDataException(DataException):
    pass