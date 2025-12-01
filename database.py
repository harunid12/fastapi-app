from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "mysql+pymysql://root:@localhost:3306/fastapi_product"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)