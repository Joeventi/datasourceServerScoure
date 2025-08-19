

methods = ["POST"]

class RouteTags:
    general = ["General"]


class GeneralPaths:
    __apiRoot = "/general"
    getUnderlyingNewsInText = f"{__apiRoot}/getUnderlyingNewsInText"
    getHistoricalPriceInText = f"{__apiRoot}/getHistoricalPriceInText"
    getUnderlyingEarningInsightInText = f"{__apiRoot}/getUnderlyingEarningInsightInText"
    getUnderlyingProfileInText = f"{__apiRoot}/getUnderlyingProfileInText"
    getUnderlyingFincStatementInText = f"{__apiRoot}/getUnderlyingFincStatementInText"
    executeResearchOnInternet = f"{__apiRoot}/executeResearchOnInternet"
    getUnderlyingUpgradeDowngradeEventTimeSeriesDataInText = f"{__apiRoot}/getUnderlyingUpgradeDowngradeEventTimeSeriesDataInText"
    getUnderlyingServicesOrProductsInText = f"{__apiRoot}/getUnderlyingServicesOrProductsInText"
    getInfoFromPersonalKB = f"{__apiRoot}/getInfoFromPersonalKB"
    getUnderlyingNewsSentimentSummary = f"{__apiRoot}/getUnderlyingNewsSentimentSummary"

class Paths:
    general = GeneralPaths