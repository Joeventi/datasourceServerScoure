

from typing import Literal


SegmentLengthUnion = Literal["very_short", "short", "medium", "long"]
KbLanguageCodeUnion = Literal["en", "zh"]
ResponseLengthUnion = Literal["short", "medium", "long"]
ModelUnion = Literal["gpt-4"]
StatusUnion = Literal["PENDING", "IN_PROGRESS", "COMPLETE", "FAILED"]
