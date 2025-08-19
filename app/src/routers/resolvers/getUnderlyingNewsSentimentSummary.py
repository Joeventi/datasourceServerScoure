

from src.models import AppRequest
from commonPyLib.sharedModels.getUnderlyingStuff import GetUnderlyingStuffInputBase

from commonPyLib.fmp import FMP
from commonPyLib.boosted import Boosted
from commonPyLib.openAI import CustomOpenAI

from starlette.concurrency import run_in_threadpool


def basicQA(text: str) -> str:
    client = CustomOpenAI.getOpenaiClient()
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": text},
        ],
        temperature=0.2,
    )
    content = response.choices[0].message.content
    if '```json' in content:
        content = content.replace('```json', '').replace('```', '')
    if '```html' in content:
        content = content.replace('```html', '').replace('```', '')
    return content


async def getUnderlyingNewsSentimentSummary(
    req: AppRequest,
    reqBody: GetUnderlyingStuffInputBase,
) -> str:
    ####
    text = "As an stock analyst."
    text += "You will be given some news, you need to read every news and summarize them and return an overall news sentiment score and a summary with not more than 120 words . \n"
    text += "All news will be finiance and stock market related, "
    text += "each news will be provided in the following format: News Title - News Content. \n"
    text += "The sentiment score must between -10 (Negative) to 10 (Positive), and 0 would be neutral. \n"
    text += "The summary must be written in point form. \n"
    text += "Your entire reponse must be in HTML format with what all tags that inside the <body> tag only. \n"
    text += "Styling must be used with Tailwind CSS with class inline style (ReactJS). \n"
    text += "Make a 10 px space between the sentimet section and the summary section. \n"
    text += "The sentiment score text color can be red for negative, blue for positive and black for neutral. \n"
    text += "The summary content should render with <li> tag. \n"
    text += "\n"
    text += "Important!!!!: DO NOT INCLUDE YOUR COMMENT OR WORKINGS IN THE RESPONSE. \n"
    text += "See the following news: \n"


    fmp = FMP()
    fmpNews = fmp.getUnderlyingNews(reqBody.getStandardTicker(), 30)
    for i, news in enumerate(fmpNews):
        if i > 25: break
        text += f"{news.title} - {news.content} \n"

    try: 
        ticker, boostedCountryCode = reqBody.getBoostedSymbolAndCountryCode()
        mapper = Boosted.getStockMapper(boostedSymbol=ticker, boostedCountryCode=boostedCountryCode)
        if mapper.main != None:
            boostedNews = Boosted.getStockNews(mapper.main.isin)
            for i, topic in enumerate(boostedNews.topics):
                if i > 25: break
                text += f"{topic.topicID} - {topic.topicDescription} \n"
    except:
        print("Error getting boosted news")
        print(ticker)
        print(boostedCountryCode)
        pass

    try:
        sentiment = await run_in_threadpool(basicQA, text)
    except Exception as e:
        sentiment = "Unable to get sentiment summary"
    return sentiment