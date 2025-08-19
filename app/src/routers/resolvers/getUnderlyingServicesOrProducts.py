


from starlette.requests import Request
from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase
from commonPyLib.helpers import SymbolConvertor
from commonPyLib.fmp import FMP


def getUnderlyingServicesOrProductsInText(
    req: Request,
    reqBody: GetUnderlyingStuffInputBase,
) -> str:
    ticker = SymbolConvertor.convert(reqBody.symbol, reqBody.symbolIdentifier, "standardTicker")
    o = FMP.getCompanyRevenueProductSegmentation(ticker)
    names = o.getProductNames()
    text = "\n".join(names)
    return text
