

from fastapi.responses import HTMLResponse
from starlette.requests import Request
from pandas import DataFrame
from fastapi import FastAPI
from .ults import Paths, methods

from .resolvers.getUnderlyingNews import getUnderlyingNewsInText
from .resolvers.getHistoricalPrice import getHistoricalPriceInText
from .resolvers.getUnderlyingEarningInsight import getUnderlyingEarningInsightInText
from .resolvers.getUnderlyingProfile import getUnderlyingProfileInText
from .resolvers.getUnderlyingFincStatement import getUnderlyingFincStatementInText
from .resolvers.executeResearchOnInternet import executeResearchOnInternet
from .resolvers.getUnderlyingUpgradeDowngradeEventTimeSeriesData import getUnderlyingUpgradeDowngradeEventTimeSeriesDataInText
from .resolvers.getUnderlyingServicesOrProducts import getUnderlyingServicesOrProductsInText
from .resolvers.getInfoFromPersonalKB import getInfoFromPersonalKBInText
from .resolvers.getUnderlyingNewsSentimentSummary import getUnderlyingNewsSentimentSummary
from .lmChartResolvers.getPreictionImg import getPredictionImg
from .lmChartResolvers.getFiveDaysPrediction import getFiveDaysPrediction


def createRouter(app: FastAPI):
    ######
    #####
    app.add_api_route(
        path= Paths.general.getUnderlyingNewsInText,
        endpoint = getUnderlyingNewsInText, 
        methods=methods,
        description="Get the latest news of a stock.",
        operation_id="getUnderlyingNews",
    )
    app.add_api_route(
        path=Paths.general.getHistoricalPriceInText,
        endpoint=getHistoricalPriceInText,
        methods=methods,
        description="Get the historical price of a stock.",
        operation_id="getHistoricalPrice",
    )
    app.add_api_route(
        path=Paths.general.getUnderlyingEarningInsightInText,
        endpoint=getUnderlyingEarningInsightInText,
        methods=methods,
        description="Get the earnings insight of a stock.",
        operation_id="getUnderlyingEarningInsight",
    )
    app.add_api_route(
        path=Paths.general.getUnderlyingProfileInText,
        endpoint=getUnderlyingProfileInText,
        methods=methods,
        description="Get the company profile.",
        operation_id="getUnderlyingProfile",
    )
    app.add_api_route(
        path=Paths.general.getUnderlyingFincStatementInText,
        endpoint=getUnderlyingFincStatementInText,
        methods=methods,
        description="Get the financial statement of a company.",
        operation_id="getUnderlyingFincStatement",
    )
    app.add_api_route(
        path=Paths.general.executeResearchOnInternet,
        endpoint=executeResearchOnInternet,
        methods=methods,
        description="To retrieves the latest information or data from multiple reliable sources on the internet.",
        operation_id="executeResearchOnInternet",
    )
    app.add_api_route(
        path=Paths.general.getUnderlyingUpgradeDowngradeEventTimeSeriesDataInText,
        endpoint=getUnderlyingUpgradeDowngradeEventTimeSeriesDataInText,
        methods=methods,
        description="Get sell-side analysts'upgrade downgrade event time series data of a stock.",
        operation_id="getUnderlyingUpgradeDowngradeEventTimeSeriesData",
    )
    app.add_api_route(
        path=Paths.general.getUnderlyingServicesOrProductsInText,
        endpoint=getUnderlyingServicesOrProductsInText,
        methods=methods,
        description="Get the names of services or products of a company's revenue segmentation.",
        operation_id="getUnderlyingServicesOrProducts",
    )
    app.add_api_route(
        path=Paths.general.getInfoFromPersonalKB,
        endpoint=getInfoFromPersonalKBInText,
        methods=methods,
        description="Get the information from Personal KB, it is a process that takes time. KB ID is needed to specify the knowledge base.",
        operation_id="getInfoFromPersonalKB",
    )
    app.add_api_route(
        methods=["GET"],
        path="/mlchart/getPredictionImg/{imgID}",
        description="Get the input data chart for prediction, by providing the imgID at the end of the url",
        endpoint=getPredictionImg,
        operation_id="getPredictionImg",
    )
    app.add_api_route(
        methods=methods,
        path="/mlchart/getPrediction",
        description="Get the prediction for the next N days",
        endpoint=getFiveDaysPrediction,
        operation_id="getFiveDaysPrediction",
    )
    app.add_api_route(
        methods=methods,
        path=Paths.general.getUnderlyingNewsSentimentSummary,
        description="Get the sentiment summary of the news of a stock. It returns in HTML string format.",
        endpoint=getUnderlyingNewsSentimentSummary,
        operation_id="getUnderlyingNewsSentimentSummary",
    )


__all__ = ["createRouter"]