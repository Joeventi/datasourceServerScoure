

from starlette.requests import Request

from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase
from commonPyLib.fmp import FMP
from commonPyLib.helpers import SymbolConvertor

def getUnderlyingProfileInText(
    req: Request,
    reqBody: GetUnderlyingStuffInputBase,
) -> str:
    ticker = SymbolConvertor.convert(reqBody.symbol, reqBody.symbolIdentifier, "standardTicker")
    profile = FMP.getCompanyProfile(ticker)
    return profile.toText()
