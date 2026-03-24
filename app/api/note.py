from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.config import get_db
from app.models.note import Note

router = APIRouter()

# 查询当前用户所有笔记
@router.get("/list", summary="获取用户笔记列表")
def get_notes(user_id: int, db: Session = Depends(get_db)):
    notes = db.query(Note).filter(Note.user_id == user_id).order_by(Note.create_time.desc()).all()
    return {"code": 200, "msg": "查询成功", "data": notes}

# 查询单条笔记详情
@router.get("/detail/{note_id}", summary="获取笔记详情")
def get_note_detail(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")
    return {"code": 200, "msg": "查询成功", "data": note}
