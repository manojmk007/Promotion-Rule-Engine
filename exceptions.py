class InvalidInputException(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message

class RuleEvaluationException(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.message = message