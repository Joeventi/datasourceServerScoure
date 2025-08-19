
from pydantic import BaseModel, Field
from typing import Literal


FptUnion = Literal["A", "Q1", "Q2", "Q3", "Q4", None]
ActEstIndicatorUnion = Literal["Act", "Est"]

class BqlQueryBuilder(BaseModel):
    bbTicker: str
    bbField: str
    fpt: FptUnion = None
    fpr: str = Field(default=None, description="Year, Format: YYYY")
    currency: str = None

    def getWithClause(self) -> str:
        conditions = []
        if self.fpt != None:
            conditions.append(f"FPT={self.fpt}")
        if self.fpr != None:
            conditions.append(f"FPR={self.fpr}")
        if self.currency != None:
            conditions.append(f"CURRENCY={self.currency}")
        if len(conditions) == 0: return ""
        return f"with({', '.join(conditions)})"

    def toQueryString(self) -> str:
        return f"get({self.bbField}) for(['{self.bbTicker}']) {self.getWithClause()}"
