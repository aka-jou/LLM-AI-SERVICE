class ModelException(Exception):
    pass


class ModelNotLoadedException(ModelException):
    pass


class ModelPredictionException(ModelException):
    pass


class InsufficientDataException(ModelException):
    pass