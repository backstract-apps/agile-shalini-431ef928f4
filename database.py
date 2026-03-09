

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d5a25becae0d4ffa9fa49cd1ceed4200-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMwMzM5ODIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkMTBmLTcyMDEtN2I4Ni1iMDM0LTRiMmYzNmZhMjk5OSJdfSwicnciOnsibnMiOlsiMDE5Y2QxMGYtNzIwMS03Yjg2LWIwMzQtNGIyZjM2ZmEyOTk5Il19fSwicmlkIjoiOGFmNGQ1MGItNjBiZi00MjdkLWI0ODQtY2UwZDJmODRjYmZhIn0.jGsqGLsXp7qoNewPGWV_HpFey49zsIt8mROCdWGc1x0f9fjalmULdaeEJzD-u-hgZB5XaDGmvmf6aGKsDt5lDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

