
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


from dotenv import load_dotenv
# асинхронное подключение к бд
load_dotenv()
# prod
# SQL_DB_URL = (f"postgresql+asyncpg://{os.getenv('POSTGRESQL_USER')}"
#               f":{os.getenv('POSTGRESQL_PASSWORD')}"
#               f"@{os.getenv('POSTGRESQL_HOST')}:"
#               f"{os.getenv('POSTGRESQL_PORT')}"
#               f"/{os.getenv('POSTGRESQL_DATABASE')}")
#local
SQL_DB_URL = "sqlite+aiosqlite:///./auction.db"


engine = create_async_engine(SQL_DB_URL,echo=True)
async_session = async_sessionmaker(engine)


