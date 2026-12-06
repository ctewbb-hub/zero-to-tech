from fastapi import FastAPI
from pydantic import BaseModel
# pydantic:数据解析和校验；BaseModel:数据模型基类，继承它可以定义数据模型类
app = FastAPI()

profile = {
    "heroTitle": "关于我",
    "heroSubtitle": "项目，创意，灵感，心得，我的作品",
}

class AnalyzeRequest(BaseModel):
    text: str


@app.get("/api/profile")
def get_profile():
    return profile

@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):   # 这个API请求的请求体必须符合我的要求：AnalyzeRequest类
    return {
        "text": req.text,
        "score": 0.5,
        "label": "偏平静",
        "pinyin": "（模块 6 再说）",
    }
