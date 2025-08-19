

from .bqlQueryBuilder import BqlQueryBuilder, FptUnion
from .bloombergBase import BloombergBase
import pandas as pd
from blp.blp import BlpQuery
from .fieldMappers import ProductSegmentMapper
from commonPyLib.helpers.file import FileHelper, AppFolderPath
import os

def convertDfDateToStr(df: pd.DataFrame, dateCol: str) -> str | None:
    try:
        df[dateCol] = pd.to_datetime(df[dateCol]).dt.strftime('%Y-%m-%d')
        return df[dateCol].iloc[0]
    except:
        return None



class ValuationDataDownloader:

    @staticmethod
    def getFiscalYearEndDate(bbTicker: str) -> str:
        bqlQuery = BqlQueryBuilder(
            bbTicker=bbTicker,
            bbField="is_eps().period_end_date",
            fpt="A",
        )
        df = BloombergBase.runBqlQuery(bqlQuery.toQueryString())
        if df.empty: return None
        return convertDfDateToStr(df, 'value')

    @staticmethod
    def getQuarterEndDate(bbTicker: str, fpr: str, fpt: FptUnion, bbClient: BlpQuery | None = None) -> str:
        bqlQuery = BqlQueryBuilder(
            bbTicker=bbTicker,
            bbField="is_eps().period_end_date",
            fpt=fpt,
            fpr=fpr,
        )
        df = BloombergBase.runBqlQuery(bqlQuery.toQueryString(), bbClient=bbClient)
        if df.empty: return None
        return convertDfDateToStr(df, 'value')
    
    @staticmethod
    def getStatementItemValue(query: str, bbClient: BlpQuery | None = None) -> float | None:
        df = BloombergBase.runBqlQuery(query, bbClient=bbClient)
        if df.empty: return None
        return df['value'].iloc[0]
    
    @staticmethod
    def getProductSegmentMapper(bbTicker: str, bbClient: BlpQuery | None = None) -> ProductSegmentMapper:
        filePath = f"{AppFolderPath.bloomberg.productSegmentMapper}/{bbTicker}.csv"
        FileHelper.createFolderIfNotExists(filePath)
        df = pd.DataFrame()
        if os.path.exists(filePath): 
            df = pd.read_csv(filePath, dtype={'secondary_value': str})
        else: 
            q = f"""get(segment_name().level, segment_name) for(segments('{bbTicker}'))"""
            df = BloombergBase.runBqlQuery(q, "segmentID", bbClient=bbClient)
            df = df[df['secondary_name'] == "ORDER"]
            if df.empty == False: df.to_csv(filePath, index=False)
        #####
        mapper = ProductSegmentMapper(bbTicker=bbTicker)
        for index, row in df.iterrows():
            mapper.addItem(row['segmentID'], row['value'], row['secondary_value'])
        return mapper
   
