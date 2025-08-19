

from .ults.mongoClientBase import MongoClientBase
from .collections.underlyingTargetPRiceChangeEvent import UnderlyingTargetPriceChangeEventMongoController
from .collections.watchListItem import WatchListItemMongoController
from .collections.symbolMapper import SymbolMapperMongoController
from .collections.userWatchListMeta import UserWatchListMetaMongoController
from .collections.docStorage import DocStorageMongoController
from .collections.bloombergStatementItem import BloombergStatementItemMongoController
from .collections.siliconMaterialPriceData import SiliconMaterialPriceDataMongoController
from .collections.keyStore import KeyStoreController


class QuantAppMongo(MongoClientBase):

    def __init__(self):
        super().__init__(dbName = "quantProd")

    def initCollections(self):
        self.underlyingTargetPriceChangeEvent = UnderlyingTargetPriceChangeEventMongoController(
            self.getCollection("underlyingTargetPriceChangeEvent")
        )
        self.keyStore = KeyStoreController(self.getCollection("keyStore"))


class WisdomiMongo(MongoClientBase):

    def __init__(self):
        super().__init__(dbName = "wisdomi")
    
    def initCollections(self):
        self.watchListItem = WatchListItemMongoController(self.getCollection("watchListItem"))
        self.userWatchListMeta = UserWatchListMetaMongoController(self.getCollection("userWatchListMeta"))
        self.docStorage = DocStorageMongoController(self.getCollection("docStorage"))


class GeneralMongo(MongoClientBase):

    def __init__(self):
        super().__init__(dbName = "general")
    
    def initCollections(self):
        self.symbolMapper = SymbolMapperMongoController(self.getCollection("symbolMapper"))
        self.bloombergStatementItem = BloombergStatementItemMongoController(self.getCollection("bloombergStatementItem"))
        self.siliconMaterialPriceData = SiliconMaterialPriceDataMongoController(self.getCollection("siliconMaterialPriceData"))


all = [
    "QuantAppMongo",
    "WisdomiMongo",
    "GeneralMongo"
]