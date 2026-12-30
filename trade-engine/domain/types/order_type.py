from enum import Enum


class OrderType(Enum):
    NONE = "none"
    MARKET = "market"
    LIMIT = "limit"
