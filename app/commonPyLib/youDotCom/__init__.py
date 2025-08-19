
import requests
from pydantic import BaseModel, Field

apiKey = "f874fecb-3774-4c1e-a2d4-8aad76a35f65<__>1PD2aaETU8N2v5f4r7g5Ei6c"
headers = {'x-api-key': apiKey}



class YouDotComResearchResultItem(BaseModel):
    url: str
    name: str
    snippet: str


class YouDotComResearchResponse(BaseModel):
    answer: str
    searchResults: list[YouDotComResearchResultItem] = Field(alias="search_results", default=[])


class YouDotCom:

    @staticmethod
    def research(question: str, ) -> YouDotComResearchResponse:
        try:
            params = {"query": question}
            response = requests.get(
                url= "https://chat-api.you.com/research", 
                params= params, 
                headers= headers,
                timeout=240
            )
            data =response.json()
            return YouDotComResearchResponse(**data)
        except Exception as e:
            print(e)
    


__all__ = ["YouDotCom"]