import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_HOST = os.getenv("POSTGRES_HOST", "localhost")
DATABASE_PORT = os.getenv("POSTGRES_PORT", "5432")
DATABASE_NAME = os.getenv("POSTGRES_DB")
DATABASE_USER = os.getenv("POSTGRES_USER")
DATABASE_PASSWORD = os.getenv("POSTGRES_PASSWORD")

missing_variables = [
    name
    for name, value in {
        "POSTGRES_DB": DATABASE_NAME,
        "POSTGRES_USER": DATABASE_USER,
        "POSTGRES_PASSWORD": DATABASE_PASSWORD,
    }.items()
    if not value
]

if missing_variables:
    missing = ", ".join(missing_variables)
    raise RuntimeError(f"Missing required database environment variable(s): {missing}")

DATABASE_URL = f"postgresql+psycopg2://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
