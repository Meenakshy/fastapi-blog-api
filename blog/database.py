from sqlalchemy import create_engine

SQLALCHEMY_DATABASE_DATABASE_URL = 'sqlite:///./blog.db:'
connect_args = {"check_same_thread": False}


engine = create_engine(SQLALCHEMY_DATABASE_DATABASE_URL, connect_args=connect_args)

