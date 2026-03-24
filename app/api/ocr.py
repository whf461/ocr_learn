from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.config import get_db, Base, engine  # 复用全局数据库配置
from app.models.note import Note  # 确保存在笔记模型
import os
import shutil

# 🔥 仅保留单层前缀，杜绝路由重复
router = APIRouter(prefix="/ocr", tags=["OCR模块"])

# 自动创建uploads目录
os.makedirs("uploads", exist_ok=True)
# 项目启动自动建表，解决MySQL无表报错
Base.metadata.create_all(bind=engine)

@router.post("/recognize")
def recognize_image(
    file: UploadFile = File(...),
    user_id: int = 1,
    db: Session = Depends(get_db)
):
    # 校验文件格式，拦截422/500
    allowed_types = ["image/jpeg", "image/png", "image/jpg"]
    if file.content_type not in allowed_types:
        raise HTTPException(status_code=422, detail="仅支持JPG/PNG格式图片")
    
    # 安全保存文件，规避命名异常
    safe_name = f"{os.urandom(4).hex()}_{os.path.basename(file.filename)}"
    file_path = os.path.join("uploads", safe_name)
    
    try:
        with open(file_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"文件保存失败：{str(e)}")

    # MySQL写入容错，失败自动回滚
    try:
        content = "OCR识别功能待完善"
        # 补全file_name赋值，提取图片原始文件名
        file_name = file.filename
        # 写入数据库
        note = Note(
            user_id=user_id,
            file_name=file_name,
            image_path=file_path,
            content=content
        )
        db.add(note)
        db.commit()
        db.refresh(note)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"数据入库失败：{str(e)}")
    finally:
        file.file.close()

    return {
        "code": 200,
        "msg": "上传成功",
        "data": {"note_id": note.id, "image_path": file_path}
    }
