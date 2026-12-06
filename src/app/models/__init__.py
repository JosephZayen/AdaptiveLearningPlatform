from sqlalchemy import create_engine, select, Engine
from sqlalchemy.orm import Session
from .base import Base
#方便导入
from .chat import ChatSession
from .event import Event
from .paper import Paper, Problem
from .textbook import Textbook, Chapter
from .user import User
from typing import Optional

def init_db(url: Optional[str] ="sqlite:///instance.sqlite") -> Engine:
    """
    *Params*
        url: 需要URL转义，尤其是/，可以查阅unified tutorial create_engine部分
    """
    engine = create_engine(url, echo=True)
    Base.metadata.create_all(engine)
    return engine

engine = init_db()