from pydantic import Field, BaseModel

class Symbol(BaseModel):
    id: str = Field(default=None,alias='_id', )
    companyName: str = None
    standardTicker: str = None
    bbTicker: str = None
    boostedSymbol: str = None
    countryCode: str = None
    currency: str = None

class CreateSymbolInput(Symbol):
    
    def toMongoObj(self):
        return self.model_dump(exclude_none=True)

class EditSymbolInput(Symbol):

    def toMongoObj(self):
        return self.model_dump(exclude={'id'})