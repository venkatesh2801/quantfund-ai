from sqlalchemy import Column, Integer, String, Float
from .base import Base


class MutualFund(Base):
    __tablename__ = "mutual_funds"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    expense_ratio = Column(Float)
    inception_date = Column(String)  # ISO date string
