from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# pydantic:数据解析和校验；BaseModel:数据模型基类，继承它可以定义数据模型类
app = FastAPI()
# 设置中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],    #后端认可前端的请求头
    allow_methods=["GET","POST"],
)


profile = {
  "heroTitle": "关于我",
  "heroSubtitle": "项目，创意，灵感，心得，我的作品",
  "featuredWork": {
    "kicker": "作品",
    "title": "文字实验室",
    "copy": "拼音和情绪，挖掘中文里的细节",
    "linkLabel": "打开作品",
  },
  "identity": {
    "motto": "已识乾坤大，尤怜草木青",
    "learning": "零到全栈",
  },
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
