

from pydantic import BaseModel
from pymongo import errors, ASCENDING, DESCENDING
import pandas as pd

from ..ults.customCollection import CustomCollection
from commonPyLib.helpers import DateHelper


class TargetPriceChangeEventBase(BaseModel):
    publishedAt: int
    bbTicker: str
    content: str


class TargetPriceChangeEvent(TargetPriceChangeEventBase):
    pass

    def toPromptText(self):
        dataTime = DateHelper.convertFromUnix(self.publishedAt, "%Y-%m-%d %H:%M:%S", 8)
        return f"{self.bbTicker}, {self.content}. {dataTime}"
    
    def toDateContentText(self):
        dataTime = DateHelper.convertFromUnix(self.publishedAt, "%Y-%m-%d", 8)
        return f"Target Price Change - {self.content} on {dataTime}."


class CreateTargetPriceChangeEventInput(TargetPriceChangeEventBase):

    def toMongoInputObj(self):
        return {
            "publishedAt": self.publishedAt,
            "bbTicker": self.bbTicker,
            "content": self.content
        }


class CreateManyTargetPriceChangeEventInput(BaseModel):
    data: list[CreateTargetPriceChangeEventInput] = []
    
    @classmethod
    def initFromBloombergALCFsDF(cls, df: pd.DataFrame, theLatestPublishInDB: int = None) -> "CreateManyTargetPriceChangeEventInput":
        data = []
        for index, row in df.iterrows():
            date = row["Date"]
            time = row["Time"]
            publishedAt = DateHelper.convertToUnix(f"{date} {time}", '%m/%d/%Y %H:%M:%S', 8)
            if theLatestPublishInDB != None and publishedAt <= theLatestPublishInDB: continue
            data.append(CreateTargetPriceChangeEventInput(
                publishedAt = publishedAt,
                bbTicker = row["Ticker"],
                content = row["Condition"]
            ))
        return cls(data=data)
    
    def cleanUpBeforeLatestUpdateDate(self, latestUpdateDate: int = None):
        if latestUpdateDate == None: return
        self.data = [item for item in self.data if item.publishedAt > latestUpdateDate]
    
    def toMongoInputObj(self) -> list[dict]:
        return [item.toMongoInputObj() for item in self.data]




class UpgradeDowngradeTimeSeriesDataItem(BaseModel):
    date: str
    numberOfUpgrade: int = 0
    numberOfDowngrade: int = 0
    contents: list[str] = []

    def toListOfPromptText(self) -> list[str]:
        arr = []
        for content in self.contents:
            arr.append(f"Target Price Change - {content} on {self.date}.")
        return arr


class UpgradeDowngradeItem(BaseModel):
    numberOfUpgrade: int = 0
    numberOfDowngrade: int = 0
    timeSeriesData: list[UpgradeDowngradeTimeSeriesDataItem] = []

    def addToTimeSeries(self, date: str, content: str, isUpgrade: bool):
        index = next((i for i, x in enumerate(self.timeSeriesData) if x.date == date), None)
        if index == None:
            self.timeSeriesData.append(UpgradeDowngradeTimeSeriesDataItem(
                date = date,
                numberOfUpgrade = 1 if isUpgrade else 0,
                numberOfDowngrade = 1 if not isUpgrade else 0,
                contents = [content],
            ))
        else:
            self.timeSeriesData[index].contents.append(content)
            if isUpgrade: self.timeSeriesData[index].numberOfUpgrade += 1
            else: self.timeSeriesData[index].numberOfDowngrade += 1

class UnderlyingUpgradeDowngradeAnalyzer(BaseModel):
    data: dict[str, UpgradeDowngradeItem] = {}

    def add(self, item: TargetPriceChangeEventBase):
        sentence = item.content.lower()
        bbTicker = item.bbTicker
        date = DateHelper.convertFromUnix(item.publishedAt, "%Y-%m-%d", 8)
        isTickerInData = bbTicker in self.data
        if "increase" in sentence or "upgrade" in sentence:
            if isTickerInData:
                self.data[bbTicker].numberOfUpgrade += 1
            else:
                self.data[bbTicker] = UpgradeDowngradeItem(numberOfUpgrade=1)
            self.data[bbTicker].addToTimeSeries(date, item.content, True)
        if "decrease" in sentence or "downgrade" in sentence:
            if isTickerInData:
                self.data[bbTicker].numberOfDowngrade += 1
            else:
                self.data[bbTicker] = UpgradeDowngradeItem(numberOfDowngrade=1)
            self.data[bbTicker].addToTimeSeries(date, item.content, False)
    
    def getByBBTicker(self, bbTicker: str) -> UpgradeDowngradeItem | None:
        if bbTicker in self.data:
            return self.data[bbTicker]
        else:
            return None
        
    def reset(self):
        self.data = {}

    def getTimeSeriseDataByTicker(self, bbTicker: str) -> list[UpgradeDowngradeTimeSeriesDataItem]:
        if bbTicker in self.data:
            return self.data[bbTicker].timeSeriesData
        else:
            return []
        
    def toPrompt(self, bbTicker: str, includeSystemMsg: bool = True) -> str:
        d = self.getTimeSeriseDataByTicker(bbTicker)
        sysMsg = "Upgrade/Downgrade Time Series Data: \n"
        content = ""
        for item in d:
            texts = item.toListOfPromptText()
            for text in texts:
                content += f"{text}\n"
        if includeSystemMsg: return sysMsg + content
        return content



class UnderlyingTargetPriceChangeEventMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection

    
    def getLatestPublishedAt(self) -> int:
        d = self.collection.find(
            sort=[("publishedAt", DESCENDING)],
            limit=1
        )
        if d == None: return None
        if len(d) == 0: return None
        return d[0]["publishedAt"]
    

    def createMany(self, input: CreateManyTargetPriceChangeEventInput) -> bool:
        try:
            self.collection.createMany(input.toMongoInputObj())
            return True
        except errors.BulkWriteError as e:
            print(e.details)
            raise e
        except Exception as e:
            print(e)
            raise e
        
    def getAllBetweenDate(self, dateFrom: int, dateTo: int) -> list[dict]:
        return self.collection.find({
            "publishedAt": {
                "$gte": dateFrom,
                "$lte": dateTo
            }
        })
    
    def getTickersBetweenDate(self, bbTickers: list[str], dateFrom: int, dateTo: int) -> list[TargetPriceChangeEvent]:
        d = self.collection.find({
            "publishedAt": {
                "$gte": dateFrom,
                "$lte": dateTo
            },
            "bbTicker":  {"$in": bbTickers},
        })
        if d == None: return None
        if len(d) == 0: return []
        return [TargetPriceChangeEvent(**x) for x in d]
    
    def getByTicker(self, bbTicker: str, limit: int = 30) -> list[TargetPriceChangeEvent]:
        arr = self.collection.find(
            query={"bbTicker": bbTicker}, 
            sort=[("publishedAt", DESCENDING)], 
            limit=limit
        )
        if arr == None: return None
        if len(arr) == 0: return []
        return [TargetPriceChangeEvent(**x) for x in arr]
    