

import pymongo
from pymongo.collection import Collection
from bson.objectid import ObjectId

class CustomCollection:

    def __init__(self, collection) -> None:
        self.model: Collection = collection
    
    def createUniqueIndex(self, fieldName):
        self.model.create_index(fieldName, unique=True)

    def create(self, data):
        try:
            obj = self.model.insert_one(data)
            data['_id'] = str(obj.inserted_id)
            return data
        except Exception as e:
            print(e)
            raise e

    def createMany(self, data):
        results = self.model.insert_many(data)
        arr = []
        for i, obj in enumerate(data):
            obj['_id'] = str(results.inserted_ids[i])
            arr.append(obj)
        return arr
    
    def updateById(self, _id, data):
        try:
            result = self.model.update_one({"_id" :ObjectId(_id)}, {"$set": data})
            if result.acknowledged == True:
                newObj = self.findByID(_id)
                return newObj    
            return None
        except Exception as e:
            print(e)
            raise e
    
    def find(self, query = {}, sort = [("$natural", pymongo.ASCENDING)], limit = 0, fields: dict = None):
        results = self.model.find(query, fields).sort(sort).limit(limit)
        arr = []
        for result in results:
            result['_id'] = str(result['_id'])
            arr.append(result)
        return arr
    
    def findOne(self, query):
        result = self.model.find_one(query)
        if result:
            result['_id'] = str(result['_id'])
        return result
    
    def findByID(self, id: str): 
        return self.findOne({"_id": ObjectId(id)})


    def drop(self):
        self.model.drop()
        return True

    def agg(self, query = {},):
        results = self.model.aggregate(query)
        return results

    def deleteByID(self, id) -> bool:
        try:
            result = self.model.delete_one({"_id" :ObjectId(id)})
            return result.acknowledged
        except Exception as e:
            raise e
    
    def deleteAll(self) -> bool:
        result = self.model.delete_many({})
        return result.acknowledged

    def bulkWrite(self, queries):
        result = self.model.bulk_write(queries)
        return result

    def findByIDs(self, ids: list[str]) -> list[dict]:
        objectIds = [ObjectId(id) for id in ids]
        results = self.model.find({"_id": {"$in": objectIds}})
        matchedObjects = []
        for result in results:
            result['_id'] = str(result['_id'])
            matchedObjects.append(result)
        return matchedObjects

    