from commonPyLib.mongo.ults.customCollection import CustomCollection
from .models import (
    WatchListMeta,
    CreateWatchListMetaInput,
)

class UserWatchListMetaMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection

    def createWatchList(self, input: CreateWatchListMetaInput) -> WatchListMeta:
        data = self.collection.create(input.toMongoInputObj())
        if data == None: return None
        return WatchListMeta(**data)

    def getWatchList(self, watchListID: str) -> WatchListMeta:
        data = self.collection.findOne({"_id": watchListID})
        if data == None: return None
        return WatchListMeta(**data)

    def getAllMyWatchLists(self, userID: str) -> list[WatchListMeta]:
        data = self.collection.find({"userID": userID})
        if data == None: return []
        return [WatchListMeta(**row) for row in data]
    
    

