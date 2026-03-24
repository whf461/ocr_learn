# app/db.py
# 数据库表模型，适配OCR接口传参，修复非空约束报错
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

# ------------------------------
# OCR笔记表（修复非空约束）
# ------------------------------
class Note(Base):
    __tablename__ = "note"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    # 关键修复：改为nullable=True，允许空值，适配接口传参
    file_name = Column(String(255), nullable=True)
    image_path = Column(String(255), nullable=False)
    content = Column(Text, nullable=True)
    create_time = Column(DateTime, default=datetime.utcnow)

# ------------------------------
# 用户表（原有结构不变）
# ------------------------------
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
