
from pydantic import BaseModel
import pandas as pd
from commonPyLib.helpers.file import FileHelper
from.ults import BoostedCountryCodeEnum

class BoostedWatchlistContent(BaseModel):
    bbTicker: str
    consensusRecommendation: str | None = None
    previousConsensusRecommendation: str | None = None
    numberOfStrongBuys: int = 0
    numberOfBuys: int = 0
    numberOfHolds: int = 0
    numberOfSells: int = 0
    numberOfStrongSells: int = 0
    risk: str | None = None
    reward: str | None = None
    avgRating: float = 0


class BoostedWatchlistContents(BaseModel):
    data: list[BoostedWatchlistContent] = []

    @classmethod
    def loadFromLocalDF(cls, fullPath: str):
        if not FileHelper.isFileExist(fullPath):
            raise Exception("File does not exist")
        df = pd.read_csv(fullPath)
        df = df.replace({pd.NA: None, "": None, "nan": None, float("nan"): None})
        items = []
        for i , row in df.iterrows():
            ticker = row["TICKER"]
            country = row["COUNTRY"]
            bbTicker = f"{ticker} US Equity"
            if country == BoostedCountryCodeEnum.ch:
                bbTicker = f"{ticker} CH Equity"
            if country == BoostedCountryCodeEnum.hk:
                bbTicker = f"{ticker} HK Equity"
            if country == BoostedCountryCodeEnum.tw:
                bbTicker = f"{ticker} TT Equity"
            item = BoostedWatchlistContent(
                bbTicker=bbTicker,
                consensusRecommendation= row.get("CONSENSUS RECOMMENDATION", "N/A"),
                previousConsensusRecommendation = row.get("PREVIOUS CONSENSUS RECOMMENDATION", "N/A"),
                numberOfStrongBuys = row.get("NUM STRONG BUYS", 0),
                numberOfBuys= row.get("NUM BUYS", 0),
                numberOfHolds= row.get("NUM HOLDS", 0),
                numberOfSells= row.get("NUM SELLS", 0),
                numberOfStrongSells= row.get("NUM STRONG SELLS", 0),
                risk= row.get("RISK", "N/A"),
                reward = row.get("REWARD", "REWARD"),
                avgRating = row.get("AVERAGE RATING", 0)
            )
            items.append(item)
        return cls(data=items)
    
    def getByBBTicker(self, bbTicker: str) -> BoostedWatchlistContent | None:
        for item in self.data:
            if item.bbTicker == bbTicker:
                return item
        return None

