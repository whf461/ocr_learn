from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from datetime import datetime
from app.core.config import Base

class Note(Base):
    __tablename__ = "note"
    # 表字段定义
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    file_name = Column(String(255), nullable=False)
    image_path = Column(String(500), nullable=False)
    content = Column(Text, nullable=True)
    create_time = Column(DateTime, default=datetime.now)

# 初始化数据表
def init_note_db():
    from app.core.config import engine
    Base.metadata.create_all(bind=engine)
