from context import TestContext
from enums import FlowType
from visitors.api_tester import ApiTester
from visitors.ui_tester import UiTester
from visitors.mobile_tester import MobileTester


class TesterFactory:

    @staticmethod
    def create(flow_type: FlowType):
        tester = None

        match flow_type:
            case FlowType.API:
                tester = ApiTester()
            case FlowType.UI:
                tester = UiTester()
            case FlowType.MOBILE:
                tester = MobileTester()
            case _:
                raise ValueError(f"Unsupported flow type: {flow_type}")

        print("CONTEXT IN FACTORY:", TestContext.get())
        TestContext.get().visitor_list.append(tester)
        return tester
