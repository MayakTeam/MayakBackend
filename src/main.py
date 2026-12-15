#!/bin/env python3
# -*- coding: utf-8 -*-
# Created by MayakDefect team (drago) on 2026-10-05

from contextlib import asynccontextmanager
from fastapi import FastAPI

from src.api import main_router
from src.elastic import close_elastic


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await close_elastic()

app = FastAPI(lifespan=lifespan)
app.include_router(main_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app",
                host="0.0.0.0",
                port=8000,
                reload=True)