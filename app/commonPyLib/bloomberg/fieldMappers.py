


from pydantic import BaseModel
from typing import Iterator


class FieldMapperBase:
    @classmethod
    def yieldFields(cls) -> Iterator[tuple[str, str]]:
        for field_name, field_value in vars(cls).items():
            if field_name.startswith('_'): continue
            if callable(getattr(cls, field_name)): continue
            yield field_name, field_value


class IncomeStatementFieldMapper(FieldMapperBase):
    costOfRevenue = "IS_COGS_TO_FE_AND_PP_AND_G"
    totalOperatingExpense = "IS_OPERATING_EXPN"
    sellingGeneralAdministrativeExpense = "IS_SG_AND_A_EXPENSE"
    rndExpense = "IS_OPEX_R_AND_D_GAAP"
    otherOperatingExpense = "IS_OTHER_OPERATING_EXPENSES"
    otherOperatingIncome = "IS_OTHER_OPER_INC"
    interestIncome = "IS_INT_INC"
    interestExpense = "IS_INT_EXPENSE"
    otherNonOperatingIncome = "IS_OTHER_NON_OPERATING_INC_LOSS"
    incomeTaxExpense = "IS_INC_TAX_EXP"


class BalanceSheetFieldMapper(FieldMapperBase):
    cashAndCashEquivalents = "BS_CASH_CASH_EQUIVALENTS_AND_STI"
    accountsAndNotesReceivable = "BS_ACCT_NOTE_RCV"
    inventory = "BS_INVENTORIES"
    otherCurrentAssets = "OTHER_CURRENT_ASSETS_DETAILED"
    ##### non current assets
    propertyPlantEquipmentNet = "CB_BS_PP_AND_E_NET"
    longTermInvestmentsAndReceivables = "BS_LT_INVEST"
    otherLongTermAssets = "BS_OTHER_ASSETS_DEF_CHRG_OTHER"
    ##### current liabilities
    payablesAndAccruals = "BS_ACCOUNTS_PAYABLE_AND_ACCRUALS"
    shortTermDebt = "BS_ST_BORROW"
    otherShortTermLiabilities = "OTHER_CURRENT_LIABS_SUB_DETAILED"
    ##### non current liabilities
    longTermDebt = "BS_LT_BORROW"
    otherLongTermLiabilities = "OTHER_NONCUR_LIABS_SUB_DETAILED"
    #### Equity
    equityBeforeMinorityInterest = "EQTY_BEF_MINORITY_INT_DETAILED"
    minorityInterest = "MINORITY_NONCONTROLLING_INTEREST"




class ProductSegmentItem(BaseModel):
    segmentID: str
    segmentName: str
    subItemIDs: list[str] = [] 
    level: int
    order: str

class ProductSegmentMapper(BaseModel):
    bbTicker: str
    items: dict[str, ProductSegmentItem] = {}
    totalLevels: int = 0

    def addItem(self, segmentID: str, segmentName: str, order: str):
        level = len(order.split('.'))
        if level > self.totalLevels: self.totalLevels = level
        self.items[segmentID] = ProductSegmentItem(
            segmentID=segmentID,
            segmentName=segmentName,
            level=level,
            order=order
        )

    def getSegmentName(self, segmentID: str) -> str | None:
        if segmentID not in self.items: return None
        return self.items[segmentID].segmentName

    def getItemByID(self, segmentID: str) -> ProductSegmentItem:
        return self.items.get(segmentID, None)

    def getAllSegmentIDs(self, maxDepth: int | None = None, includeParent: bool = True) -> list[str]:
        if maxDepth == None: return list(self.items.keys())
        arr = []
        for key, item in self.items.items():
            if item.level > maxDepth: continue
            if item.level < maxDepth:
                if len(item.subItemIDs) == 0: arr.append(key)
                else:
                    if includeParent: arr.append(key)
            if item.level == maxDepth: arr.append(key)
        return arr
