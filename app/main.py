from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from contextlib import asynccontextmanager
from src.routers import createRouter

from src.models.ctx import CTX



@asynccontextmanager
async def lifespan(app: FastAPI):
    app.ctx = CTX()
    app.ctx.start()
    yield
    app.ctx.stop()

app = FastAPI(
    lifespan=lifespan,
    title="The Quant Engine Bot Tools",
    #servers=[{"url": "https://www.thequantengine.com/botTools"}],
)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
createRouter(app)


if __name__=="__main__":
    uvicorn.run(
        "main:app" ,
        host='0.0.0.0', 
        port=5000, 
        reload = False,
    )

