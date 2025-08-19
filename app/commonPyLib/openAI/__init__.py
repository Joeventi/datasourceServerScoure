

from openai import OpenAI
apiKey = ""

class CustomOpenAI:

    @staticmethod
    def getOpenaiClient() -> OpenAI:
        client = OpenAI(api_key= apiKey,)
        return client
    

__all__ = ["CustomOpenAI"]