from fastapi import FastAPI
from app.db import Base
from app.core.config import engine
import traceback  # 新增：捕获详细错误栈
# 导入路由
from app.api import user, ocr, note
# 初始化数据库
from app.models.user import init_db
from app.models.note import init_note_db

# 启动服务自动创建所有表（修复字段缺失）
Base.metadata.create_all(bind=engine)


app = FastAPI(title="OCR学习笔记工具", version="3.0")

# 初始化所有数据表（新增异常捕获）
try:
    init_db()
    print("用户表初始化成功")
except Exception as e:
    print(f"用户表初始化失败：{str(e)}")
    print(traceback.format_exc())  # 打印完整错误栈

try:
    init_note_db()
    print("笔记表初始化成功")
except Exception as e:
    print(f"笔记表初始化失败：{str(e)}")
    print(traceback.format_exc())

# 注册路由
app.include_router(user.router, prefix="/user", tags=["用户模块"])
app.include_router(ocr.router, prefix="/ocr", tags=["OCR模块"])
app.include_router(note.router, prefix="/note", tags=["笔记模块"])

# 健康检查接口
@app.get("/")
def index():
    return {"code": 200, "msg": "Day3 服务运行正常"}

# 启动配置
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app="main:app", host="127.0.0.1", port=8000, reload=True)