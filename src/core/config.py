import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    os.makedirs("data", exist_ok=True)
    
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///data/coursera.db")
    CSV_DATA_PATH = os.getenv("CSV_DATA_PATH", "data/coursera_data.csv")
    MIN_ROWS = 1000
    
    OUTPUT_STRATEGY = os.getenv("OUTPUT_STRATEGY", "console")
    KAFKA_BROKER = os.getenv("KAFKA_BROKER", "localhost:9092")
    KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "coursera_logs")