
from boosted.api import api as boostedAPI
from boosted.api.api_type import NewsHorizon, BoostedAPIException
apiKey = "6c08cf6eb9e649bcbc89a9201ad7ed95"
from .models import StockMapper, BoostedStockNews
from .models.earningInsight import EarningInsight




class Boosted:

    @staticmethod
    def getStockMapper(boostedSymbol: str = None, isin: str = None, boostedCountryCode: str =None) -> StockMapper:
        d = boostedAPI.get_stock_mapping_alternatives(
            self = None,
            apikey = apiKey,
            symbol=boostedSymbol,
            country=boostedCountryCode,
            isin=isin,
        )
        return StockMapper(**d)
    

    @staticmethod
    def getEarningsInsights(isin: str) -> EarningInsight:
        d = boostedAPI.getEarningsInsights(apikey=apiKey, isin=isin)
        return EarningInsight.initFromBoostedDict(d)
    
    @staticmethod
    def getStockNews(isin: str) -> BoostedStockNews:
        try:
            d = boostedAPI.getStockNews(
                apikey=apiKey,
                time_horizon=NewsHorizon.ONE_MONTH,
                isin=isin,
            )
            return BoostedStockNews(**d)
        except Exception as e:
            print(str(e))
            return BoostedStockNews(summary="No news found for this stock")
    
    