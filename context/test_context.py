from threading import local


class TestContext:
    _contexts = local()

    def __init__(self, scenario_name):
        self.scenario_name = scenario_name
        self.browser = None
        self.page = None
        self.test_data = {}
        self.all_responses = {}
        self.last_response = None
        self.last_request = None
        self.visitor_list = list()

    @classmethod
    def init(cls, scenario_name):
        initialized_context = cls(scenario_name)
        cls._contexts.instance = initialized_context
        return initialized_context

    @classmethod
    def get(cls):
        return getattr(cls._contexts, "instance", None)

    @classmethod
    def remove(cls):
        if hasattr(cls._contexts, "instance"):
            del cls._contexts.instance
