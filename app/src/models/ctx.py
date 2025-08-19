

from commonPyLib.mongo import QuantAppMongo
from commonPyLib.helpers.file import AppFolderPath, FileHelper
from commonPyLib.mlChart.models import Model, Model20d
import torch

class CTX:

    def __init__(self) -> None:
        self.quantAppMongo = QuantAppMongo()
        for folderPath in [
            AppFolderPath.mlChart.folderRootPath,
            AppFolderPath.mlChart.devProject,
            AppFolderPath.mlChart.models,
            AppFolderPath.mlChart.rawData
        ]:
            FileHelper.createFolderIfNotExists(folderPath)
        self.model = Model()
        self.model20d = Model20d()

        
    def start(self):
        self.quantAppMongo.start()
        ####
        self.model.load_state_dict(torch.load(f"{AppFolderPath.mlChart.models}/cnn20250218_5_5_mix.pth", weights_only=True))
        self.model.eval()
        self.model20d.load_state_dict(torch.load(f"{AppFolderPath.mlChart.models}/cnn20250323_20_5_mix.pth", weights_only=True))
        self.model20d.eval()
        print("CTX started")

    def stop(self):
        self.quantAppMongo.stop()
        print("CTX stopped")
