
from pydantic import BaseModel, Field
from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase

from commonPyLib.helpers.date import DateHelper
from commonPyLib.helpers.file import AppFolderPath
from commonPyLib.helpers.number import NumberHelper
from commonPyLib.mlChart.createOneChart import createOneChart
from commonPyLib.fmp import FMP

import torch
from commonPyLib.mlChart.transformOneImage import transformOneImage
from typing import Literal

from src.models import AppRequest



class GetPredictionInput(GetUnderlyingStuffInputBase):
    asOfDate: str = Field(
        default=None, 
        description="The date to get the prediction for. It will use the current date if not provided. Format: YYYY-MM-DD"
    )
    lookbackDays: Literal[5, 20] = Field(
        default=5,
        description="Choose of 5 or 20 days Model for prediction. It will be 5 if not provided."
    )

class Prediction(BaseModel):
    graphDataImgID: str = Field(
        description="The ID of the graph data image. You can use it to get the Input image from the server."
    )
    modelName: str = Field(
        description="The name of the model used for prediction."
    )
    upProbability: float = Field(
        description="The probability of the stock price going up on the day of the prediction."
    )
    downProbability: float = Field(
        description="The probability of the stock price going down on the day of the prediction."
    )
    inputDateFrom: str = Field(
        description="The start date of the input data."
    )
    inputDateTo: str = Field(
        description="The end date of the input data."
    )
    prediction: str = Field(
        description="The prediction of the stock price. It will be 'Up' or 'Down'."
    )
    toPredictInDays: int = Field(
        description="The number of next tradingdays to predict."
    )




def getFiveDaysPrediction(req: AppRequest, reqBody: GetPredictionInput) -> Prediction:

    ticker = reqBody.getStandardTicker()
    end = DateHelper.getTodayStr() if reqBody.asOfDate is None else reqBody.asOfDate

    start = DateHelper.getDateFromLookbackPeriod("60d", end,)
    prices = FMP.getTickerHistoricalPrices(ticker, start, end)
    if len(prices) > 60:
        prices = prices[-60:]
    ####
    lookbackDays = reqBody.lookbackDays
    #### cal moving average
    movingAverages = []
    windowStarting = lookbackDays - 1
    for index, item in enumerate(prices):
        if index < windowStarting: 
            movingAverages.append(None)
            continue
        # Calculate moving average from the slice
        priceWindow = prices[index-windowStarting:index+1]
        closePrices = [p.close for p in priceWindow]
        movingAverage = sum(closePrices) / len(closePrices)
        movingAverages.append(movingAverage)
    ####
    prices = prices[-lookbackDays:]
    inputDateFrom = prices[0].date
    inputDateTo = prices[-1].date
    tradingDates = [p.date for p in prices]
    closes = [p.close for p in prices]
    volumes = [p.volume for p in prices]
    opens = [p.open for p in prices]
    highs = [p.high for p in prices]
    lows = [p.low for p in prices]
    movingAverages = movingAverages[-lookbackDays:]
    startDate = prices[0].date

    fileName = f"{startDate}_{end}_{ticker}_{NumberHelper.genRandomString(5)}_{NumberHelper.genRandomString(6)}"
    createOneChart(
        tradingDates = tradingDates,
        closes = closes,
        volumes = volumes,
        opens = opens,
        highs = highs,
        lows = lows,
        movingAverages = movingAverages,
        lookbackDays = lookbackDays,
        folderPath = AppFolderPath.mlChart.prodImgs,
        fileName = fileName
    )

    vectorImage = transformOneImage(lookbackDays, fileName, AppFolderPath.mlChart.prodImgs)
    vectorImage = vectorImage.unsqueeze(1)
    upProbability = 1
    downProbability = 0
    with torch.no_grad():
        if lookbackDays == 5: output = req.app.ctx.model(vectorImage)
        if lookbackDays == 20: output = req.app.ctx.model20d(vectorImage)
        prob = torch.softmax(output, dim=1)
        probList = prob.squeeze(0).tolist()
        upProbability = round(probList[0], 4)
        downProbability = round(probList[1], 4)

    return Prediction(
        graphDataImgID = f"{fileName}.png",
        modelName = "cnn5to5" if lookbackDays == 5 else "cnn20to5",
        inputDateFrom = inputDateFrom,
        inputDateTo = inputDateTo,
        upProbability = upProbability,
        downProbability = downProbability,
        prediction = "Up" if upProbability >= downProbability else "Down",
        toPredictInDays = 5 if lookbackDays == 5 else 20
    )
