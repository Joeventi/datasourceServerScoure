from pydantic import BaseModel, Field
from .ults import StatusUnion

class LongFormSection(BaseModel):
    title: str = ""
    description: str = ""
    content: str = ""

    def toText(self, indent: str = "") -> str:
        return f"{indent}{self.title}: \n{self.content}"


class Response(BaseModel):
    id: str | None = None
    title: str | None = None
    sections: list[LongFormSection] = []

    def toText(self) -> str:
        if len(self.sections) == 0: return "No contents found from Personal KB"
        text = "Below are the responses from Personal KB:\n\n"
        for i, section in enumerate(self.sections):
            text += section.toText(indent=f"{i+1}. ")
            text += "\n\n"
        return text


class GetLongFormResponseResp(BaseModel):
    id: str
    status: StatusUnion
    response: Response

    def toText(self) -> str:
        return self.response.toText()
