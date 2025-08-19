

from commonPyLib.mongo.ults.customCollection import CustomCollection

class SiliconMaterialPriceDataMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection

    def createMany(self, items: list[dict]) -> bool:
        data = self.collection.createMany(items)
        if len(data) != len(items):
            print(f"Failed to create all items, expected {len(items)}, got {len(data)}")
            return False
        return True
    
    def isDateAlreadyExist(self, date: str) -> bool:
        data = self.collection.findOne({"date": date})
        if data == None: return False
        return True