
from starlette.requests import Request
from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase
from commonPyLib.helpers import SymbolConvertor
from commonPyLib.fmp import FMP


def getUnderlyingFincStatementInText(
    req: Request,
    reqBody: GetUnderlyingStuffInputBase,
) -> str:
    ticker = SymbolConvertor.convert(reqBody.symbol, reqBody.symbolIdentifier, "standardTicker")
    fincStatements = FMP.getFincStatement(ticker)
    return fincStatements.toText()
