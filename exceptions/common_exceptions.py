class TestAutomationException(Exception):

    def __init__(self, message="Oops. Something went wrong. Please contact test.automation.teams@epam.com"):
        super().__init__(message)
