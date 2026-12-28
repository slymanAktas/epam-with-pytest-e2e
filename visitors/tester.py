from abc import ABC, abstractmethod
from .visitor import Visitor


class Tester(Visitor, ABC):
    """
    Defines the common interface for all tester implementations.

    This design is primarily based on the Abstraction principle.
    Client classes, including test classes, depend on the Tester interface
    rather than concrete implementations such as ApiTester, UiTester,
    or MobileTester.

    Clients only need to know what operations are available, not how
    those operations are implemented.

    It also supports the Dependency Inversion Principle (DIP) by making
    high-level test classes depend on an abstraction rather than concrete
    implementations.
    """

    @abstractmethod
    def register(self):
        pass

    @abstractmethod
    def login(self):
        pass

    @abstractmethod
    def logout(self):
        pass

    @abstractmethod
    def create_task(self):
        pass

    @abstractmethod
    def change_task_status(self):
        pass

    @abstractmethod
    def remove_task(self):
        pass

    @abstractmethod
    def edit_task(self):
        pass




