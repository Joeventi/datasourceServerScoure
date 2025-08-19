

from starlette.requests import Request
from commonPyLib.sharedModels.underlyingHistoricalPrice import GetUnderlyingHistoricalPriceInput
from commonPyLib.fmp import FMP
from commonPyLib.helpers import SymbolConvertor

def getHistoricalPriceInText(
    req: Request,
    reqBody: GetUnderlyingHistoricalPriceInput,
) -> str:
    ticker = SymbolConvertor.convert(reqBody.symbol, reqBody.symbolIdentifier, "standardTicker")
    prices = FMP.getTickerHistoricalPrices(ticker, reqBody.dateFrom, reqBody.dateTo)
    priceText = f"The History Stock Price from {reqBody.dateFrom} to {reqBody.dateTo}, provided in format -> ' Trade Date: Close Price ': \n"
    for p in prices:
        priceText += p.toText()
        priceText += ", "
    return priceText