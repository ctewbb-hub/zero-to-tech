from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from pypinyin import lazy_pinyin, Style
from snownlp import SnowNLP
from datetime import datetime, timezone
from storage import init_db, save_record, get_history

init_db() # 确保数据库和表都在

# pydantic:数据解析和校验；BaseModel:数据模型基类，继承它可以定义数据模型类
app = FastAPI()
# 设置中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000","http://192.168.56.1:3000"],    #后端认可前端的请求头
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

@app.get("/")
def read_root():
    return {"message": "后端服务运行正常，请访问 /docs 查看接口文档！"}

@app.get("/api/profile")
def get_profile():
    return profile

def score_label(score):
    if score >= 0.6:
        return "偏积极"
    elif score <= 0.4:
        return "偏消极"
    else:
        return "中性"

@app.post("/api/analyze")
def analyze(req: AnalyzeRequest):
    text = req.text
    score = round(SnowNLP(text).sentiments, 2)
    result = {
        "text": text,
        "score": score,
        "label": score_label(score),
        "pinyin": " ".join(lazy_pinyin(text, style=Style.TONE)),
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),  # ← 新增
    }
    save_record(result)                                                          # ← 存档到文件
    return result

@app.get("/api/history")
def history():
    return get_history(5)  # 只取最新的 5 条记录