
from blp import blp
from blp.blp import BlpQuery
from pandas import DataFrame
import pandas as pd

bloombergIP = "host.docker.internal" 

class BloombergBase:
    
    @staticmethod
    def getClient() -> BlpQuery:
        client = blp.BlpQuery(host=bloombergIP)
        return client
    
    @staticmethod
    def runBqlQuery(query: str, reNameSecurityHeader: str = "bbTicker", bbClient: BlpQuery | None = None) -> DataFrame:
        hasNoClient = False
        if bbClient is None:
            hasNoClient = True
            bbClient = BloombergBase.getClient()
            bbClient.start()
        response = bbClient.bql(expression=query)
        response.rename(columns={'security': reNameSecurityHeader}, inplace=True)
        if hasNoClient: bbClient.stop()
        return response
    
    @staticmethod
    def getTickerDataByDateRange(bbTicker: str, field: str, startDate: str, endDate: str, bbClient: BlpQuery | None = None) -> dict:
        """
        startDate and endDate should be in the format of YYYYMMDD
        Return dict of date and field value {date: fieldValue}
        """
        df = bbClient.bdh(
            securities=[bbTicker],
            fields=[field],
            start_date=startDate,
            end_date=endDate,
        )
        df["date"] = pd.to_datetime(df["date"]).dt.strftime('%Y-%m-%d')
        return dict(zip(df["date"], df[field]))
    
    @staticmethod
    def getTickersField(bbTickers: list[str], field: str, bbClient: BlpQuery | None = None) -> dict:
        df = bbClient.bdp(
            securities=bbTickers,
            fields=[field],
        )
        return dict(zip(df["security"], df[field]))
        