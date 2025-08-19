
import pymongo
from .customCollection import CustomCollection

class MongoClientBase:

    def __init__(self, dbName: str, mongoUri: str = "mongodb://host.docker.internal:27017") -> None:
        client = pymongo.MongoClient(mongoUri)
        self.dbName = dbName
        self.collections = client[dbName]

    def getCollection(self, collectionName: str) -> CustomCollection:
        return CustomCollection(collection=self.collections[collectionName])

    def initCollections(self):
        pass

    def start(self):
        self.initCollections()

    def stop(self):
        self.collections.client.close()
        print(f"MongoDB - {self.dbName} connection closed")
    

