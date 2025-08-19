

from commonPyLib.mongo.ults.customCollection import CustomCollection
from pymongo import errors


class BloombergStatementItemMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection

    def create(self, input: dict, value: float) -> dict:
        input["value"] = value
        return self.collection.create(input)
    
    def findeValue(self, query: dict) -> float | None:
        data = self.collection.findOne(query)
        if data == None: return None
        return data["value"]
    