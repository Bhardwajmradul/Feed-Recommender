from pydantic import BaseModel


class FeedItem(BaseModel):
    news_id: str
    title: str
    category: str
    score: float
    reason: str


class FeedResponse(BaseModel):
    user_id: str
    items: list[FeedItem]
    model_version: str
