import json
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, Query

from recsys.api.schemas import FeedItem, FeedResponse

app = FastAPI()

ARTICLES_PATH = Path(__file__).with_name("articles.json")

ARTICLES = json.loads(ARTICLES_PATH.read_text(encoding="utf-8"))


@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": "0.1.0",
    }


@app.get("/recommend", response_model=FeedResponse)
def recommend(
    user_id: str,
    k: Annotated[int, Query(ge=1, le=50)] = 10,
    muted: str | None = None,
):
    candidates = [article for article in ARTICLES if article["category"] != muted]

    ranked = sorted(
        candidates,
        key=lambda article: article["clicks"],
        reverse=True,
    )

    items = [
        FeedItem(
            news_id=article["news_id"],
            title=article["title"],
            category=article["category"],
            score=float(article["clicks"]),
            reason="Popular article",
        )
        for article in ranked[:k]
    ]

    return FeedResponse(
        user_id=user_id,
        items=items,
        model_version="placeholder-v1",
    )
