

from pydantic import BaseModel, Field
from starlette.requests import Request
from commonPyLib.superPowered import SuperPoweredAI
from commonPyLib.superPowered.models import GenertateLongFormResponseInput
import time


class GetInfoFromPersonalKBInput(BaseModel):
    question: str = Field(description="The prompt / query / question to search in Personal KB")
    kbID: str = Field(description="The knowledge base ID to use for searching")


def getInfoFromPersonalKBResolver(reqBody: GetInfoFromPersonalKBInput) -> str:
    input = GenertateLongFormResponseInput(
        prompt=reqBody.question,
        knowledgeBaseIds=[reqBody.kbID],
        responseLength="short",
        segmentLength="short",
    )
    generateLongFormResp = SuperPoweredAI.generateLongFormResponse(input)
    text = f"Failed to generate response from Personal KB (ID: {reqBody.kbID})"

    if generateLongFormResp.status == "FAILED": return text
    
    numberOfAttempts = 0
    totalAttempts = 10
    waitSeconds = 8

    while numberOfAttempts < totalAttempts:
        resp = SuperPoweredAI.getLongFormResponse(generateLongFormResp.id)
        print(resp.status, numberOfAttempts, generateLongFormResp.id)
        if resp.status == "COMPLETE":
            return resp.toText()
        numberOfAttempts += 1   
        time.sleep(waitSeconds)
    return text


def getInfoFromPersonalKBInText(
    req: Request,
    reqBody: GetInfoFromPersonalKBInput,
) -> str:
    return getInfoFromPersonalKBResolver(reqBody)
