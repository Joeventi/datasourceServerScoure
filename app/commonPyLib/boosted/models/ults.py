
from enum import Enum

class BoostedCountryCodeEnum(str, Enum):
    hk = "HKG"
    tw = "TWN"
    ch = "CHN"
    us = "USA"
    others = "others"

    @staticmethod
    def fromString(code: str) -> 'BoostedCountryCodeEnum':
        for member in BoostedCountryCodeEnum:
            if member.value == code: return member
        return BoostedCountryCodeEnum.others