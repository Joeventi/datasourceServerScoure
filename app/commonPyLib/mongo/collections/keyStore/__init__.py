
from pydantic import BaseModel
from typing import Literal
from commonPyLib.mongo.ults.customCollection import CustomCollection

KeyStoreSourceUnion = Literal["AMC"]

class KeyStoreItem(BaseModel):
    source: KeyStoreSourceUnion
    value: str
    amcISINs: list[str] = []


class KeyStoreController:

    def __init__(self,  collection: CustomCollection) -> None:
        self.collection = collection

    def getAMCByISIN(self, isin: str) -> str | None:
        data = self.collection.findOne({"source": "AMC", "amcISINs": {"$in": [isin]}})
        if data == None or data == {}: return None
        if "value" not in data: return None
        return data["value"]