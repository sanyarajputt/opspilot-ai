from typing import TypedDict

from shared.schemas import Case


class GraphState(TypedDict):
    case: Case
    route: str