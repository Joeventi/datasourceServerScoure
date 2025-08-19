

from src.models import AppRequest
from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase
from commonPyLib.mongo.collections.underlyingTargetPRiceChangeEvent import UnderlyingUpgradeDowngradeAnalyzer

def getUnderlyingUpgradeDowngradeEventTimeSeriesDataInText(
    req: AppRequest,
    reqBody: GetUnderlyingStuffInputBase,
) -> str:
    ctx = req.app.ctx
    upgradeDowngradeDBController = ctx.quantAppMongo.underlyingTargetPriceChangeEvent
    bbTicker = reqBody.getBBTicker()
    data = upgradeDowngradeDBController.getByTicker(bbTicker)
    analyzer = UnderlyingUpgradeDowngradeAnalyzer()
    for item in data: 
        analyzer.add(item)
    return analyzer.toPrompt(bbTicker)
