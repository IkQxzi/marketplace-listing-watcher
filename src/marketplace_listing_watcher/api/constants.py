"""Constants for the API."""

from typing import Literal

type ConditionName = Literal[
    "NEW",
    "NEW_OTHER",
    "NEW_WITH_DEFECTS",
    "CERTIFIED_REFURBISHED",
    "EXCELLENT_REFURBISHED",
    "VERY_GOOD_REFURBISHED",
    "GOOD_REFURBISHED",
    "SELLER_REFURBISHED",
    "LIKE_NEW",
    "USED_EXCELLENT",  # only Used option for some categories
    "USED_VERY_GOOD",
    "USED_GOOD",
    "USED_ACCEPTABLE",
    "FOR_PARTS_OR_NOT_WORKING",
]

type ConditionId = Literal[
    1000, 1500, 1750, 2000, 2010, 2020, 2030, 2500, 2750, 3000, 4000, 5000, 6000, 7000
]

_CONDITION_NAME_MAP: dict[ConditionName, ConditionId] = {
    "NEW": 1000,
    "NEW_OTHER": 1500,
    "NEW_WITH_DEFECTS": 1750,
    "CERTIFIED_REFURBISHED": 2000,
    "EXCELLENT_REFURBISHED": 2010,
    "VERY_GOOD_REFURBISHED": 2020,
    "GOOD_REFURBISHED": 2030,
    "SELLER_REFURBISHED": 2500,
    "LIKE_NEW": 2750,
    "USED_EXCELLENT": 3000,  # only Used option for some categories
    "USED_VERY_GOOD": 4000,
    "USED_GOOD": 5000,
    "USED_ACCEPTABLE": 6000,
    "FOR_PARTS_OR_NOT_WORKING": 7000,
}

# jic
_CONDITION_ID_MAP: dict[ConditionId, ConditionName] = {
    1000: "NEW",
    1500: "NEW_OTHER",
    1750: "NEW_WITH_DEFECTS",
    2000: "CERTIFIED_REFURBISHED",
    2010: "EXCELLENT_REFURBISHED",
    2020: "VERY_GOOD_REFURBISHED",
    2030: "GOOD_REFURBISHED",
    2500: "SELLER_REFURBISHED",
    2750: "LIKE_NEW",
    3000: "USED_EXCELLENT",  # only Used option for some categories
    4000: "USED_VERY_GOOD",
    5000: "USED_GOOD",
    6000: "USED_ACCEPTABLE",
    7000: "FOR_PARTS_OR_NOT_WORKING",
}
