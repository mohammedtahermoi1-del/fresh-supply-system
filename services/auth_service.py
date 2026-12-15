from sqlalchemy.orm import Session
from models.user import UserModel
from schemas.user_schema import UserCreate, UserLogin
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from core.config import settings
from core.database import get_db
import hashlib, jwt, datetime

security = HTTPBearer()

class AuthService:
    @staticmethod
    def hash_password(password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def register_user(db: Session, user_data: UserCreate):
        if user_data.role not in ["admin", "manager", "staff"]:
            raise HTTPException(status_code=400, detail="الصلاحية غير صالحة")
        if db.query(UserModel).filter(UserModel.username == user_data.username).first():
            raise HTTPException(status_code=400, detail="اسم المستخدم مسجل مسبقاً")
        new_user = UserModel(
            username=user_data.username,
            hashed_password=AuthService.hash_password(user_data.password),
            role=user_data.role
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    @staticmethod
    def authenticate_user(db: Session, login_data: UserLogin):
        user = db.query(UserModel).filter(UserModel.username == login_data.username).first()
        if not user or user.hashed_password != AuthService.hash_password(login_data.password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="بيانات الدخول غير صحيحة")
        payload = {
            "sub": user.username,
            "role": user.role,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        }
        token = jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        return {"access_token": token, "token_type": "bearer"}

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(credentials.credentials, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user = db.query(UserModel).filter(UserModel.username == payload.get("sub")).first()
        if not user:
            raise HTTPException(status_code=401, detail="المستخدم غير موجود")
        return user
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token غير صالح")

def require_roles(allowed_roles: list):
    def role_checker(current_user: UserModel = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(status_code=403, detail="ليس لديك صلاحية تنفيذ هذا الإجراء")
        return current_user
    return role_checker
