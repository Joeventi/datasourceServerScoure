from pydantic import BaseModel
import pandas as pd
from commonPyLib.bloomberg import BloombergBase, BlpQuery
from commonPyLib.helpers.date import DateHelper
from typing import Literal

class PriceChangeOnEarningItem(BaseModel):
    announcementDate: str
    priceChange5DBefore: float | None = None
    priceChange1DBefore: float | None = None
    priceChange1DAfter: float | None = None
    priceChange5DAfter: float | None = None
    fiscalYearPeriod: str | None = None

    def __roundFloatToPercentString(self, value: float | None) -> str | None:
        if value is None: return None
        return f"{round(value * 100, 2)}%"

    def getQuestionPrompt(self) -> str:
        text = f"The firm has released its {self.fiscalYearPeriod} earnings on {self.announcementDate}. \n"
        text += f"The stock price changed: \n"
        text += f"{self.__roundFloatToPercentString(self.priceChange5DBefore)}, 5 days before the earnings were announced. \n"
        text += f"{self.__roundFloatToPercentString(self.priceChange1DBefore)}, 1 day before the earnings were announced. \n"
        text += f"{self.__roundFloatToPercentString(self.priceChange1DAfter)}, 1 day after the earnings were announced. \n"
        text += f"{self.__roundFloatToPercentString(self.priceChange5DAfter)}, 5 days after the earnings were announced. \n\n"
        text += f"Please help to research and provide a detailed analysis of the price reaction to the earnings announcement with the following format: \n"
        text += f"1. Performance - Briefly summarize the firm's performance in this period. \n"
        text += f"2. Core Reason - Explain the core reason for the price reaction, including the next quarter's guidance / outlook if available. \n"
        return text

class PriceChangeOnEarnings(BaseModel):
    bbTicker: str
    numberOfPeriod: int = 1
    items: list[PriceChangeOnEarningItem] = []

beforeAfterUnion = Literal["Before", "After"]

class PriceChangeOnEarningDataDownloader:

    def __init__(self, bbClient: BlpQuery | None = None):
        self.hasOwnClient = False
        if bbClient is None:
            self.bbClient = BloombergBase.getClient()
            self.bbClient.start()
            self.hasOwnClient = True
        else:
            self.bbClient = bbClient

    def getFiscalYearPeriod(self, bbTicker: str, offsetPeriod: str = "-0FQ") -> str | None:
        df = self.bbClient.bdp([bbTicker], ["FISCAL_YEAR_PERIOD"], overrides=[("EQY_FUND_RELATIVE_PERIOD", offsetPeriod)])
        if df.empty:
            return None
        return df.iloc[0]['FISCAL_YEAR_PERIOD']
    
    def getAnnouncementDate(self, bbTicker: str, offsetPeriod: str = "-0FQ") -> str | None:
        df = self.bbClient.bdp([bbTicker], ["ANNOUNCEMENT_DT"], overrides=[
            ("EQY_FUND_RELATIVE_PERIOD", offsetPeriod),
            ("FUND_PER", "Q")
        ])
        if df.empty:
            return None
        df["ANNOUNCEMENT_DT"] = df["ANNOUNCEMENT_DT"].dt.strftime("%Y-%m-%d")
        return df.iloc[0]['ANNOUNCEMENT_DT']
    
    def getPriceChangeBetweenEarningDate(
            self, 
            bbTicker: str, 
            earningDate: str,
            beforeAfter: beforeAfterUnion,
            days: int
        ) -> float | None:
        dayBeforeDate = earningDate
        dayAfterDate = earningDate
        if beforeAfter == "Before": dayBeforeDate = DateHelper.addDay(earningDate, -days)
        if beforeAfter == "After": dayAfterDate = DateHelper.addDay(earningDate, days)
        query = f"""
            let (
                #prevPrice = px_last(dates={dayBeforeDate}, fill=PREV).value;
                #nextPrice = px_last(dates={dayAfterDate}, fill=NEXT).value;
                #priceChange = (#nextPrice - #prevPrice) / #prevPrice;
            )
            get(#priceChange)
            for(['{bbTicker}'])
        """
        df = self.bbClient.bql(query)
        if df.empty: return None
        return df.iloc[0]['value']

    def get(self, bbTicker: str, numberOfPeriod: int = 4) -> PriceChangeOnEarnings:
        ern = PriceChangeOnEarnings(bbTicker=bbTicker, numberOfPeriod=numberOfPeriod)
        for i in range(numberOfPeriod):
            offsetPeriod = f"-{i}FQ"
            print(f"Getting data for {bbTicker} with offset period {offsetPeriod}")
            fiscalYearPeriod = self.getFiscalYearPeriod(bbTicker, offsetPeriod)
            announcementDate = self.getAnnouncementDate(bbTicker, offsetPeriod)
            if announcementDate is None:
                print(f"No announcement date found for {bbTicker} with offset period {offsetPeriod}")
                continue
            priceChange5DBefore = self.getPriceChangeBetweenEarningDate(bbTicker, announcementDate, "Before", 5)
            priceChange1DBefore = self.getPriceChangeBetweenEarningDate(bbTicker, announcementDate, "Before", 1)
            priceChange1DAfter = self.getPriceChangeBetweenEarningDate(bbTicker, announcementDate, "After", 1)
            priceChange5DAfter = self.getPriceChangeBetweenEarningDate(bbTicker, announcementDate, "After", 5)
            ern.items.append(PriceChangeOnEarningItem(
                announcementDate=announcementDate,
                priceChange5DBefore=priceChange5DBefore,
                priceChange1DBefore=priceChange1DBefore,
                priceChange1DAfter=priceChange1DAfter,
                priceChange5DAfter=priceChange5DAfter,
                fiscalYearPeriod=fiscalYearPeriod
            ))
        if self.hasOwnClient:
            self.bbClient.stop()
        return ern
