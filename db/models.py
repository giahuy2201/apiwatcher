from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.dialects.sqlite import JSON
from db.database import Base

class APITable(Base):
    __tablename__ = "apis"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    url = Column(String, nullable=False)
    method = Column(String, default="GET")
    headers = Column(JSON, nullable=True)   # stored as JSON
    body = Column(JSON, nullable=True)      # stored as JSON
    interval = Column(Integer, default=60)
    fields = Column(JSON, nullable=True)    # {field_name: jsonpath}
