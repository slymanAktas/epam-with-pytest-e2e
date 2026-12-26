from abc import ABC, abstractmethod
from .visitor import Visitor


class Tester(Visitor, ABC):

    @abstractmethod
    def register(self):
        pass

    @abstractmethod
    def login(self):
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
