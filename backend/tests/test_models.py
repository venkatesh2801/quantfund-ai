import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.models.base import Base
from src.models.user import User
from src.models.mutual_fund import MutualFund


@pytest.fixture(scope="module")
def db_session():
    engine = create_engine("sqlite:///:memory:", echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()


def test_user_model_crud(db_session):
    user = User(username="alice", hashed_password="secret")
    db_session.add(user)
    db_session.commit()
    assert user.id is not None
    fetched = db_session.query(User).filter_by(username="alice").first()
    assert fetched is not None
    assert fetched.hashed_password == "secret"


def test_mutual_fund_model_crud(db_session):
    fund = MutualFund(symbol="ABC", name="Alpha Fund", expense_ratio=0.5, inception_date="2020-01-01")
    db_session.add(fund)
    db_session.commit()
    assert fund.id is not None
    fetched = db_session.query(MutualFund).filter_by(symbol="ABC").first()
    assert fetched.name == "Alpha Fund"
