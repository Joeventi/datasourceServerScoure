

from starlette.requests import Request
from commonPyLib.boosted import Boosted
from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase
from commonPyLib.helpers import SymbolConvertor


def getUnderlyingEarningInsightInText(
    req: Request,
    reqBody: GetUnderlyingStuffInputBase,
) -> str:
    try: 
        symbol, countryCode = SymbolConvertor.convert(reqBody.symbol, reqBody.symbolIdentifier, "boostedSymbol")
        mapper = Boosted.getStockMapper(boostedSymbol=symbol, boostedCountryCode=countryCode)
        earningInsight = Boosted.getEarningsInsights(mapper.getIsin())
        return earningInsight.toText()
    except Exception as e:
        print("Error in getUnderlyingEarningInsightInText")
        print(e)
        return f"No earnings insights available for {reqBody.symbol}"
