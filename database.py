

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-aeafb3cf9ed6424ea45550a93a555fd4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODExNjk0MjksInAiOnsicm9hIjp7Im5zIjpbIjAxOWViNWY4LTkyMDEtNzEwZS04ZDQ2LTI4OGZkZjVhMWU2MCJdfSwicnciOnsibnMiOlsiMDE5ZWI1ZjgtOTIwMS03MTBlLThkNDYtMjg4ZmRmNWExZTYwIl19fSwicmlkIjoiZDUyMWViYjQtNDczYS00ZWQ5LWIxOGUtZDEzNTBiYzcyOGJmIn0.2BRzI4oDLbivVMRD5xn2-FgHbHUaIt5qc-XyjFWtQONSxhx1M-WF74uZZF4QIisDBX4cY7TU0zV0w9rUt9BzBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

