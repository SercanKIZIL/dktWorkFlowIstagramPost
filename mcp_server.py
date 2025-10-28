from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
import asyncio
from ai_service import AIService
from instagram_service import InstagramService
from telegram_bot import TelegramBot

app = FastAPI(title="Instagram AI Post MCP Server", version="1.0.0")

# Services
ai_service = AIService()
instagram_service = InstagramService()

class PostRequest(BaseModel):
    idea: str
    user_context: str = ""
    context: Optional[Dict] = None

class PostResponse(BaseModel):
    success: bool
    content: Optional[str] = None
    error: Optional[str] = None
    tokens_used: Optional[int] = None

class ReviewRequest(BaseModel):
    content: str
    criteria: Optional[List[str]] = None

class ReviewResponse(BaseModel):
    success: bool
    review: Optional[str] = None
    suitable: bool = False
    score: Optional[int] = None
    suggestions: Optional[List[str]] = None

class ImageRequest(BaseModel):
    content: str

class ImageResponse(BaseModel):
    success: bool
    image_url: Optional[str] = None
    image_base64: Optional[str] = None
    prompt: Optional[str] = None
    error: Optional[str] = None

class InstagramPostRequest(BaseModel):
    content: str
    image_url: Optional[str] = None
    media_urls: Optional[List[str]] = None
    hashtags: Optional[List[str]] = None

class InstagramPostResponse(BaseModel):
    success: bool
    post_id: Optional[str] = None
    url: Optional[str] = None
    error: Optional[str] = None

@app.get("/")
async def root():
    return {"message": "Instagram AI Post MCP Server", "status": "running"}

@app.post("/generate-post", response_model=PostResponse)
async def generate_post(request: PostRequest):
    """
    AI ile Instagram post içeriği üretir
    """
    try:
        result = await ai_service.generate_post_content(
            idea=request.idea,
            user_context=request.user_context
        )
        
        return PostResponse(
            success=result['success'],
            content=result.get('content'),
            error=result.get('error'),
            tokens_used=result.get('tokens_used')
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/review-content", response_model=ReviewResponse)
async def review_content(request: ReviewRequest):
    """
    İçeriği gözden geçirir ve uygunluk değerlendirmesi yapar
    """
    try:
        result = await ai_service.review_content(request.content)
        
        return ReviewResponse(
            success=result['success'],
            review=result.get('review'),
            suitable=result.get('suitable', False)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate-image", response_model=ImageResponse)
async def generate_image(request: ImageRequest):
    """
    İçerik için dil terapisi temalı görsel üretir
    """
    try:
        result = await ai_service.generate_image(request.content)
        
        return ImageResponse(
            success=result['success'],
            image_url=result.get('image_url'),
            image_base64=result.get('image_base64'),
            prompt=result.get('prompt'),
            error=result.get('error')
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/post-to-instagram", response_model=InstagramPostResponse)
async def post_to_instagram(request: InstagramPostRequest):
    """
    Instagram'a post paylaşır
    """
    try:
        result = await instagram_service.post_to_instagram(
            content=request.content,
            image_url=request.image_url
        )
        
        return InstagramPostResponse(
            success=result['success'],
            post_id=result.get('post_id'),
            url=result.get('url'),
            error=result.get('error')
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/instagram-insights/{post_id}")
async def get_instagram_insights(post_id: str):
    """
    Instagram post istatistiklerini alır
    """
    try:
        result = await instagram_service.get_instagram_insights(post_id)
        
        if result['success']:
            return {"success": True, "insights": result['insights']}
        else:
            raise HTTPException(status_code=400, detail=result['error'])
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """
    Sistem sağlık kontrolü
    """
    return {
        "status": "healthy",
        "services": {
            "ai_service": "active",
            "instagram_service": "active",
            "mcp_server": "active"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
