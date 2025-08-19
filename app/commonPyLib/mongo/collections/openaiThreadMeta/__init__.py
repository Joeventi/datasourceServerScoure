from commonPyLib.mongo.ults.customCollection import CustomCollection
from commonPyLib.helpers.date import DateHelper
from pydantic import BaseModel

class OpenAIThreadMeta(BaseModel):
    threadID: str | None = None
    title: str | None = None
    createdAt: int
    updatedAt: int


class OpenAIThreadMetaMongoController:

    def __init__(self, collection: CustomCollection) -> None:
        self.collection = collection

    def createThread(self, threadID: str, title: str) -> OpenAIThreadMeta:
        currentTime = DateHelper.getCurrentUnixTime()
        data = self.collection.create({
            "threadID": threadID,
            "title": title,
            "createdAt": currentTime,
            "updatedAt": currentTime,
        })
        if data == None: return None
        return OpenAIThreadMeta(**data)
    
    def updateTitle(self, threadID: str, title: str) -> OpenAIThreadMeta:
        currentTime = DateHelper.getCurrentUnixTime()
        data = self.collection.findOne({"threadID": threadID,})
        if data == None: return None
        data = self.collection.updateById(data["_id"], {
            "title": title,
            "updatedAt": currentTime,
        })
        if data == None: return None
        return OpenAIThreadMeta(**data)
    
    def updateThreadUpdatedAtOnly(self, threadID: str) -> OpenAIThreadMeta:
        currentTime = DateHelper.getCurrentUnixTime()
        data = self.collection.findOne({"threadID": threadID,})
        if data == None: return None
        data = self.collection.updateById(data["_id"], {
            "updatedAt": currentTime,
        })
        if data == None: return None
        return OpenAIThreadMeta(**data)
    
    def deleteThread(self, threadID: str) -> bool:
        data = self.collection.findOne({"threadID": threadID,})
        if data == None: return False
        data = self.collection.deleteByID(data["_id"])
        if data == None: return False
        return True
    
    
