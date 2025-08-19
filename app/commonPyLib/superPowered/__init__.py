

import requests
from pydantic import BaseModel, Field
from .models import (
    CreateDocWithRawTextInput,
    CreateDocWithRawTextResp,
    QueryKnowledgeBaseInput,
    QueryKnowledgeBaseResp,
    CreateKnowledgeBaseInput,
    CreateKnowledgeBaseResp,
    KnowledgeBaseListResp,
    GetDocumentByIDResp,
    GenertateLongFormResponseInput,
    GenerateLongFormResponseResp,
)

from .models.longFormResponse import GetLongFormResponseResp

baseUrl = "https://api.superpowered.ai"


def baseRequest(method: str, url: str, data: dict = None) -> dict:
    resp = requests.request(
        method = method,
        url = f"{baseUrl}{url}", 
        json=data,
        auth=(
            'server_3b98ca26c0c78e5427fe18b65314a3c1', 
            'IciggtNdUqhX7fC1fsszHtZUw6rekkqzFEQ2W69txps'
        )
    )
    return resp.json()


class SuperPoweredAI(BaseModel):
    
    @staticmethod
    def createDocWithRawText(input: CreateDocWithRawTextInput) -> CreateDocWithRawTextResp:
        url = f"/v1/knowledge_bases/{input.knowledgeBaseID}/documents/raw_text"
        jsonResp = baseRequest("POST", url, input.toSubmitObj())
        return CreateDocWithRawTextResp(**jsonResp)
    
    @staticmethod
    def queryKnowledgeBase(input: QueryKnowledgeBaseInput) -> QueryKnowledgeBaseResp:
        url = f"/v1/knowledge_bases/query"
        jsonResp = baseRequest("POST", url, input.toSubmitObj())
        print(jsonResp["ranked_results"][0]["metadata"]["document"])
        return QueryKnowledgeBaseResp(**jsonResp)
    
    @staticmethod
    def createKnowledgeBase(input: CreateKnowledgeBaseInput) -> CreateKnowledgeBaseResp:
        url = f"/v1/knowledge_bases"
        jsonResp = baseRequest("POST", url, input.toSubmitObj())
        return CreateKnowledgeBaseResp(**jsonResp)

    @staticmethod
    def getKnowledgeBaseList() -> KnowledgeBaseListResp:
        url = f"/v1/knowledge_bases"
        jsonResp = baseRequest("GET", url, )
        return KnowledgeBaseListResp(**jsonResp)
    
    @staticmethod
    def getDocumentByID(knowledgeBaseID: str, documentID: str) -> GetDocumentByIDResp:
        url = f"/v1/knowledge_bases/{knowledgeBaseID}/documents/{documentID}"
        jsonResp = baseRequest("GET", url)
        return GetDocumentByIDResp(**jsonResp)

    @staticmethod
    def deleteChatThread(threadID: str) -> str:
        url = f"/v1/chat/threads/{threadID}"
        jsonResp: str = baseRequest("DELETE", url)
        return jsonResp

    @staticmethod
    def generateLongFormResponse(input: GenertateLongFormResponseInput) -> GenerateLongFormResponseResp:
        url = "/v1/long_form"
        jsonResp = baseRequest("POST", url, input.toSubmitObj())
        return GenerateLongFormResponseResp(**jsonResp)
    
    @staticmethod
    def getLongFormResponse(id: str) -> GetLongFormResponseResp:
        url = f"/v1/long_form/{id}"
        jsonResp = baseRequest("GET", url)
        return GetLongFormResponseResp(**jsonResp)