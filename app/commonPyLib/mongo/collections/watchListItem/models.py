
from pydantic import BaseModel, Field

class AddItemToWatchListInput(BaseModel):
    watchListID: str
    symbolID: str

    def toFindOneMongoObj(self) -> dict:
        return {"watchListID": self.watchListID, "symbolID": self.symbolID}


class WatchListItem(BaseModel):
    id: str = Field(alias="_id")
    watchListID: str
    symbolID: str