from sqlalchemy import create_engine, text

SQLALCHEMY_DATABASE_URL = "postgresql://leads_user:xX1y887cH9IIw0q4@localhost/leads_db"
engine = create_engine(SQLALCHEMY_DATABASE_URL)

with engine.connect() as connection:
    result = connection.execute(text("SELECT 1"))
    print(result.fetchone())  # Deve printar (1,)
