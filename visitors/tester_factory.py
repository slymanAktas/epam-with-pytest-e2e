from enums import FlowType
from visitors.api_tester import ApiTester
from visitors.ui_tester import UiTester
from visitors.mobile_tester import MobileTester


class TesterFactory:

    @staticmethod
    def create(flow_type: FlowType):
        match flow_type:
            case FlowType.API:
                return ApiTester()
            case FlowType.UI:
                return UiTester()
            case FlowType.MOBILE:
                return MobileTester()
            case _:
                raise ValueError(f"Unsupported flow type: {flow_type}")
