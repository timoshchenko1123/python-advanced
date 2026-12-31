from fastapi import FastAPI

from routes import router

app = FastAPI(
    title="contactless_parking",
    description="веб-приложение для бесконтактной оплаты парковки",
    version="1.0.0",
)

app.include_router(router)
