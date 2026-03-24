from sqlalchemy import Column, Integer, String
from app.core.config import Base

# 用户表模型
class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, comment="用户名")
    password = Column(String(255), nullable=False, comment="密码")

# 初始化表（启动时自动建表）
def init_db():
    from app.core.config import engine
    Base.metadata.create_all(bind=engine)
