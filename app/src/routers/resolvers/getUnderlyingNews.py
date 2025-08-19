
from starlette.requests import Request
from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase
from commonPyLib.fmp import FMP
from commonPyLib.helpers import SymbolConvertor

def getUnderlyingNewsInText(
    req: Request,
    reqBody: GetUnderlyingStuffInputBase,
) -> str:
    ticker = SymbolConvertor.convert(reqBody.symbol, reqBody.symbolIdentifier, "standardTicker")
    news = FMP.getUnderlyingNews(ticker)
    newsText = ""
    for n in news:
        newsText += n.toText()
        newsText += "\n"
    return newsText