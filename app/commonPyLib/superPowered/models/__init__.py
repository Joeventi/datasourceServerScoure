from pydantic import BaseModel, Field
from typing import Literal
from .ults import SegmentLengthUnion, KbLanguageCodeUnion, ResponseLengthUnion, ModelUnion, StatusUnion



class CreateDocWithRawTextInput(BaseModel):
    content: str = Field(description="The raw text content of the document")
    autoContext: bool = Field(
        description="Whether to automatically prepend document-level context to every chunk. Cannot be True when 'chunkHeader' is set",
        default=True
    )
    title: str = Field(
        description="Title of the document",
    )
    suppId: str | None = Field(
        description="An optional supplemental ID for internal use, leave it None",
        default=None
    )
    chunkHeader: str | None = Field(
        description=(
            "A string that will be prepended to each chunk of text."
            "For example, if you upload a document that represents a chapter in a book, you could set the value to "
            "'CHAPTER 1: This chapter provides an in-depth look into X, Y, and Z' and "
            "each chunk will start with it. "
            "You can leave it as None and let the machine to if needed."
        ),
        default=None
    )
    knowledgeBaseID: str

    def toSubmitObj(self) -> dict:
        obj = {
            "content": self.content,
            "auto_context": self.autoContext,
        }
        if self.title != None: obj["title"] = self.title
        if self.suppId != None: obj["supp_id"] = self.suppId
        if self.chunkHeader != None: obj["chunk_header"] = self.chunkHeader
        return obj


class DocumentBase(BaseModel):
    content: str | None = None
    title: str | None = None
    linkToSource: str | None = Field(alias="link_to_source", default=None)
    suppId: str = Field(alias="supp_id")
    description: str
    chunkHeader: str | None = Field(alias="chunk_header", default=None)
    vectorizationStatus: str = Field(alias="vectorization_status")
    fileName: str | None = Field(alias="file_name", default=None)
    fileExtension: str = Field(alias="file_extension")
    documentType: str = Field(alias="document_type")
    id: str
    knowledgeBaseId: str = Field(alias="knowledge_base_id")
    createdOn: int = Field(alias="created_on")


class CreateDocWithRawTextResp(DocumentBase):

    def toText(self) -> str:
        txt = ""
        txt += f"Title: {self.title}\n"
        txt += f"Information Saved On: {self.createdOn}\n"
        txt += f"Content: \n"
        txt += self.content
        return txt


class GetDocumentByIDResp(DocumentBase):
    
        def toText(self) -> str:
            txt = ""
            txt += f"Title: {self.title}\n"
            txt += f"Information Saved On: {self.createdOn}\n"
            txt += f"Content: \n"
            txt += self.content
            return txt


class QueryKnowledgeBaseInput(BaseModel):
    asyncQuery: bool = False
    knowledgeBaseIds: list[str] = []
    query: str = Field(description="The query to send to the knowledge base")
    summarizeResults: bool = False
    useAutoQuery: bool = False
    segmentLength: SegmentLengthUnion = "medium"
    autoQueryGuidance: str = None

    def toSubmitObj(self) -> dict:
        obj = {
            "async": self.asyncQuery,
            "knowledge_base_ids": self.knowledgeBaseIds,
            "query": self.query,
            "summarize_results": self.summarizeResults,
            "use_auto_query": self.useAutoQuery,
            "segment_length": self.segmentLength,
        }
        if self.autoQueryGuidance != None: obj["auto_query_guidance"] = self.autoQueryGuidance
        return obj
    

class QueryKnowledgeBaseRespRankedResultItemMetaData(BaseModel):
    document: DocumentBase 
    documentID: str = Field(alias="document_id")
    knowledgeBaseID: str = Field(alias="knowledge_base_id")
    accountID: str = Field(alias="account_id")
    resultType: str = Field(alias="result_type")
    numChunks: int = Field(alias="num_chunks")

class QueryKnowledgeBaseRespRankedResultItem(BaseModel):
    content: str
    cosineSimilarity: float = Field(alias="cosine_similarity")
    metaData: QueryKnowledgeBaseRespRankedResultItemMetaData = Field(alias="metadata")
    rerankerScore: float = Field(alias="reranker_score")

    def toText(self) -> str:
        t = f"Title: {self.metaData.document.title}\n"
        t += f"Document ID: {self.metaData.documentID}\n"
        t += f"Knowledge Base ID: {self.metaData.knowledgeBaseID}\n"
        t += f"Content: {self.content}\n"
        return t

class QueryKnowledgeBaseResp(BaseModel):
    rankedResults: list[QueryKnowledgeBaseRespRankedResultItem] = Field(alias="ranked_results", default=[])
    summary: str | None = None

    def toText(self) -> str:
        text = ""
        if self.summary != None:
            text += f"Summary of query results: \n {self.summary}\n"
            text += "___________________________________________ \n"
        text += f"There are total of {len(self.rankedResults)} results found:\n\n"
        for i, result in enumerate(self.rankedResults):
            text += f"Result {i+1}: \n {result.toText()}\n"
        return text

class CreateKnowledgeBaseInput(BaseModel):
    title: str
    languageCode: KbLanguageCodeUnion = "en"
    type: str = "unstructured"
    suppId: str | None = None
    description: str | None = None

    def toSubmitObj(self) -> dict:
        obj = {
            "title": self.title,
            "language_code": self.languageCode,
            "type": self.type,
        }
        if self.suppId != None: obj["supp_id"] = self.suppId
        if self.description != None: obj["description"] = self.description
        return obj
    

class CreateKnowledgeBaseResp(BaseModel):
    title: str
    languageCode: KbLanguageCodeUnion = Field(alias="language_code")
    type: str
    suppId: str = Field(alias="supp_id")
    description: str
    id: str
    createdOn: int = Field(alias="created_on")
    storageBytes: int = Field(alias="storage_bytes")
    documentCount: int = Field(alias="document_count")

    def toText(self) -> str:
        return (
            "Knowledge Base Created Successfully!, "
            f"the knowledge base ID is {self.id}"
        )
    

class KnowledgeBaseListItem(BaseModel):
    title: str
    languageCode: KbLanguageCodeUnion = Field(alias="language_code")
    type: str
    suppId: str = Field(alias="supp_id")
    description: str
    id: str
    createdOn: int = Field(alias="created_on")
    storageBytes: int = Field(alias="storage_bytes")
    documentCount: int = Field(alias="document_count")

    def toText(self) -> str:
        return (
            f"Title: {self.title}\n"
            f"Language Code: {self.languageCode}\n"
            f"Type: {self.type}\n"
            f"Supplemental ID: {self.suppId}\n"
            f"Description: {self.description}\n"
            f"Knowledge Base ID: {self.id}\n"
            f"Created On: {self.createdOn}\n"
            f"Storage Bytes: {self.storageBytes}\n"
            f"Document Count: {self.documentCount}\n"
        )
    
class KnowledgeBaseListResp(BaseModel):
    knowledgeBases: list[KnowledgeBaseListItem] = Field(alias="knowledge_bases")
    nextPageToken: str | None = Field(alias="next_page_token")

    def toText(self) -> str:
        txt = ""
        for kb in self.knowledgeBases:
            txt += kb.toText()
            txt += "\n"
        return txt



class GenertateLongFormResponseInput(BaseModel):
    prompt: str = Field(description="The prompt / query / question to generate a response for")
    knowledgeBaseIds: list[str] = Field(description="The knowledge base IDs to use for generating the response")
    segmentLength: SegmentLengthUnion = Field(default="medium",description="Medium is the best, due to the balance between the quality and the speed, DO NOT CHANGE THIS")
    responseLength: ResponseLengthUnion = Field(default="medium",description="Medium is the best, due to the balance between the quality and the speed, DO NOT CHANGE THIS")
    model: ModelUnion = Field(default="gpt-4", description="Do not change this")
    temperature: float = Field(default=0.2, description="Do not change this")
    useWebSearch: bool = Field(default=False, description="Do not change this")

    def toSubmitObj(self) -> dict:
        obj = {
            "prompt": self.prompt,
            "knowledge_base_ids": self.knowledgeBaseIds,
            "segment_length": self.segmentLength,
            "response_length": self.responseLength,
            "model": self.model,
            "temperature": self.temperature,
        }
        return obj

class GenerateLongFormResponseResp(BaseModel):
    id: str
    status: StatusUnion


