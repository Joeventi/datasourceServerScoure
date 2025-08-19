

from commonPyLib.mongo.ults.customCollection import CustomCollection
from pydantic import BaseModel, Field
from typing import Literal


DocumentLevelUnion = Literal["company", "sector", "market", "other"]

class Document(BaseModel):
    id: str = Field(alias="_id", default=None)
    reportTitle: str | None = None
    publishedBy: str | None = None
    publishedDate: str | None = None
    summary: str | None = None
    keyContent: str | None = None
    documentLevel: DocumentLevelUnion = "company"
    companyNames: list[str] = []
    bbgs: list[str] = []
    sectors: list[str] = []
    markets: list[str] = []
    tags: list[str] = []

    def __arrToText(self, arr: list[str]) -> str:
        if len(arr) == 0: return ""
        return ", ".join(arr)

    def toKBText(self) -> str:
        text = ""
        if self.reportTitle:
            text += f"Report Title: {self.reportTitle}\n"
        if self.publishedBy:
            text += f"Published By: {self.publishedBy}\n"
        if self.publishedDate:
            text += f"Published Date: {self.publishedDate}\n"
        if self.summary:
            text += f"Summary: {self.summary}\n"
        if self.keyContent:
            text += f"Key Content: {self.keyContent}\n"
        if self.documentLevel:
            text += f"Document Level: {self.documentLevel}\n"
        text += f"Document Related Company Names: {self.__arrToText(self.companyNames)}\n"
        text += f"Document Related BBGs: {self.__arrToText(self.bbgs)}\n"
        text += f"Document Related Sectors: {self.__arrToText(self.sectors)}\n"
        text += f"Document Related Markets: {self.__arrToText(self.markets)}\n"
        text += f"Document Related Tags: {self.__arrToText(self.tags)}\n"
        return text


class DocStorageMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection
        self.collection.createUniqueIndex("reportTitle")


    def search(self, text: str, fields: dict | None = None) -> list[Document]:
        '''
            the fields argument is a dictionary of fields to be returned in the search results.
            e.g. fields = {"title": 1, "summary": 1, "keyContent": 1} will return only the title, summary and keyContent fields in the search results.
        '''
        query = {"$or": [
            {"reportTitle": {"$regex": text, "$options": "i"}},
            {"summary": {"$regex": text, "$options": "i"}},
            {"keyContent": {"$regex": text, "$options": "i"}},
            {"companyNames": {"$regex": text, "$options": "i"}},
            {"bbgs": {"$regex": text, "$options": "i"}},
            {"sectors": {"$regex": text, "$options": "i"}},
            {"markets": {"$regex": text, "$options": "i"}},
            {"tags": {"$regex": text, "$options": "i"}}
        ]}
        data = self.collection.find(query, fields=fields)
        return [Document(**doc) for doc in data]
    

    def create(self, document: Document):
        self.collection.create(document.model_dump(exclude_none=True))

    def getManyByIDs(self, ids: list[str]) -> list[Document]:
        data = self.collection.findByIDs(ids)
        return [Document(**doc) for doc in data]
