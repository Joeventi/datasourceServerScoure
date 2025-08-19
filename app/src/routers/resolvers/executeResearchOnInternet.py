


from starlette.requests import Request
from commonPyLib.youDotCom import YouDotCom
from pydantic import BaseModel, Field


class ExecuteResearchOnInternetInput(BaseModel):
    question: str = Field(description="The question/query to ask the internet")



def executeResearchOnInternet(
    req: Request,
    reqBody: ExecuteResearchOnInternetInput,
) -> str:
    try:
        resp = YouDotCom.research(reqBody.question)
        return resp.answer
    except Exception as e:
        print(e)
        raise Exception("Failed to execute research on the internet")