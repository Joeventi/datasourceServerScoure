from commonPyLib.mongo.ults.customCollection import CustomCollection
from .models import (
    AddItemToWatchListInput,
    WatchListItem,
)
from pymongo import errors


class WatchListItemMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection

    def addItemToWatchList(self, input: AddItemToWatchListInput) -> WatchListItem:
        od = self.collection.create(input.toMongoInputObj())
        if od != None: raise errors.DuplicateKeyError("Underlying already exists in watch list")
        od = self.collection.create(input.model_dump(exclude_none=True))
        return WatchListItem(**od)

    def createMany(self, watchListID: str, symbolIDs: list[str]) -> list[WatchListItem]:
        existingItems = self.collection.find({
            "watchListID": watchListID,
            "symbolID": {"$in": symbolIDs}
        })
        existingSymbolIDs = set(item["symbolID"] for item in existingItems)
        newSymbolIDs = [symbolID for symbolID in symbolIDs if symbolID not in existingSymbolIDs]
        if not newSymbolIDs: return []
        data = self.collection.createMany(
            [{"watchListID": watchListID, "symbolID": symbolID} for symbolID in newSymbolIDs]
        )
        return [WatchListItem(**row) for row in data]
    
    def getWatchListItems(self, watchListID: str) -> list[WatchListItem]:
        d = self.collection.find({"watchListID": watchListID})
        if d == None: return []
        return [WatchListItem(**row) for row in d]
