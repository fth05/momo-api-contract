from pydantic import BaseModel, Field

class MomoAsk(BaseModel):
    """店鋪核心關聯資訊"""
    entpCode: str = Field(..., min_length=1, description="店家代號")

class ShopHeader(BaseModel):
    """店鋪標頭資訊，包含基本屬性與評分"""
    shopName: str = Field(..., min_length=1, description="店名")
    shopFitRate: str = Field(..., description="店鋪滿意度評分") 
    isFollow: bool
    momoAsk: MomoAsk

class ShopDetailData(BaseModel):
    shopHeader: ShopHeader

class DataWrapper(BaseModel):
    shopDetailData: ShopDetailData

class ShopDetailContract(BaseModel):
    """Shop Detail API 根結構與業務合約驗證"""
    success: bool
    
    resultCode: str = Field(..., description="API 業務狀態碼")
    data: DataWrapper