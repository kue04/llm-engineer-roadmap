from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# 这是数据库文件地址
# sqlite:///./test.db 表示：在当前项目目录下创建一个 test.db 文件
DATABASE_URL = "sqlite:///./test.db"

# 创建数据库引擎
# connect_args={"check_same_thread": False} 是 SQLite 常见配置
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# 创建“数据库会话工厂”
# 以后每次要操作数据库，就会先拿一个 SessionLocal()
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# 这是给 FastAPI 用的依赖函数
# 每次请求来了，都会临时拿一个数据库连接
# 用完后自动关闭
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()