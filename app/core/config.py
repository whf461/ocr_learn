import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# 固定项目根目录，保证路径统一
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ===================== MySQL专属配置（替换为你的真实信息）=====================
# 格式：mysql+pymysql://用户名:密码@数据库地址:端口/数据库名
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/ocr_note_db"

# MySQL无需check_same_thread参数，直接置空
connect_args = {}

# MySQL专用引擎配置，适配高并发、防断开
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args=connect_args,
    pool_recycle=3600,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    echo=False
)

# 全局会话工厂（注册、OCR模块共用）
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 数据库依赖：容错回滚+安全关闭，防止死锁
def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()
