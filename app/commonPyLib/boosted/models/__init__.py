

from pydantic import BaseModel, Field
from typing import Any

class StockMapperItem(BaseModel):
    gbiID: int = Field(alias = "gbi_id", default = None)
    isin: str = None
    symbol: str = None
    country: str = None
    currency: str = None
    name: str = None
    isPrimaryTradingItem: bool = Field(alias = "is_primary_trading_item", default = None)


class StockMapper(BaseModel):
    main: StockMapperItem = Field(alias = "stock_mapping", default = None)
    error: Any = None
    alternatives: list[StockMapperItem] = []

    def getIsin(self) -> str:
        return self.main.isin
    
class BoostedStockNewsItem(BaseModel):
    newsId: str = None
    headline: str = None
    url: str = None
    summary: str = None
    source: str = None
    publishedAt: str = None

class BoostedStockNewsTopic(BaseModel):
    topicID: str = Field(alias = "topicId", defualt = None)
    topicLabel: str = None
    topicDescription: str = None
    topicPolarity: str = None
    newsItems: list[BoostedStockNewsItem] = []

class BoostedStockNews(BaseModel):
    summary: str = None
    topics: list[BoostedStockNewsTopic] = []