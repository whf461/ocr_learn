from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.config import get_db
from app.models.user import User

router = APIRouter()

class UserInfo(BaseModel):
    username: str
    password: str

# 注册接口（对接MySQL）
@router.post("/register", summary="用户注册")
def user_register(user: UserInfo, db: Session = Depends(get_db)):
    # 判空校验
    if not user.username or not user.password:
        raise HTTPException(status_code=400, detail="用户名或密码不能为空")
    # 校验用户名是否重复
    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(status_code=400, detail="用户名已存在")
    # 新建用户对象
    new_user = User(
        username=user.username,
        password=user.password  # 正式环境建议加密，Day2先存明文
    )
    # 写入数据库并提交
    db.add(new_user)
    db.commit()
    # 刷新获取最新数据
    db.refresh(new_user)
    return {"code": 200, "msg": "注册成功", "user_id": new_user.id, "username": new_user.username}

# 补充完整的登录接口（对接MySQL）
@router.post("/login", summary="用户登录")
def user_login(user: UserInfo, db: Session = Depends(get_db)):
    # 1. 判空校验
    if not user.username or not user.password:
        raise HTTPException(status_code=400, detail="用户名或密码不能为空")
    
    # 2. 查询用户是否存在
    db_user = db.query(User).filter(User.username == user.username).first()
    if not db_user:
        raise HTTPException(status_code=400, detail="用户名不存在")
    
    # 3. 校验密码（正式环境建议用哈希对比，此处先明文）
    if db_user.password != user.password:
        raise HTTPException(status_code=400, detail="密码错误")
    
    # 4. 登录成功返回用户信息
    return {
        "code": 200,
        "msg": "登录成功",
        "user_id": db_user.id,
        "username": db_user.username
    }