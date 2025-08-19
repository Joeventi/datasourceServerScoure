from pydantic import BaseModel, Field


class WatchListMeta(BaseModel):
    id: str = Field(alias="_id")
    name: str = None
    userId: str = None


class CreateWatchListMetaInput(BaseModel):
    name: str = None
    userId: str = None
    includeDefaultItems: bool = True

    def toMongoInputObj(self):
        return {
            "name": self.name,
            "userId": self.userId,
        }
