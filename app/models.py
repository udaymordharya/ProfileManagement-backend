from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, func
from .database import Base


class User(Base):
	__tablename__ = "users"
	id = Column(Integer, primary_key=True, index=True)
	email = Column(String(255), unique=True, nullable=False, index=True)
	password_hash = Column(String(255), nullable=False)
	name = Column(String(255), nullable=True)
	bio = Column(Text, nullable=True)
	created_at = Column(TIMESTAMP, server_default=func.now())
	updated_at = Column(TIMESTAMP, server_default=func.now(), onupdate=func.now())