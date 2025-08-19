


from fastapi import FastAPI
from starlette.requests import Request

from .ctx import CTX

class CustomApp(FastAPI):
    ctx: CTX

class AppRequest(Request):
    app: CustomApp