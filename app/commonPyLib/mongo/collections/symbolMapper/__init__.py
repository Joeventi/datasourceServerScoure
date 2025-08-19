from commonPyLib.mongo.ults.customCollection import CustomCollection
from .models import Symbol


class SymbolMapperMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection
        self.collection.createUniqueIndex("bbTicker")

    def search(self, searchText: str) -> list[Symbol]:
        ooq = {"$regex": searchText, "$options": "i"}
        data = self.collection.find({"$or": [
            {"ric": ooq}, 
            {"companyName": ooq},
            {"standardTicker": ooq},
            {"bbTicker": ooq},
        ]}, limit=10)
        return [Symbol(**row) for row in data]
    
    def findByID(self, id: str) -> Symbol:
        data = self.collection.findByID(id)
        if data == None: return None
        return Symbol(**data)

    def findByIDs(self, ids: list[str]) -> list[Symbol]:
        data = self.collection.findByIDs(ids)
        return [Symbol(**row) for row in data]
    
    def findByBBTickers(self, bbTickers: list[str]) -> list[Symbol]:
        data = self.collection.find({"bbTicker": {"$in": bbTickers}})
        if data == None: return None
        return [Symbol(**row) for row in data]