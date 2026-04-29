import os
from src.core.config import Config
from src.dal.repository import SqlAlchemyRepository
from src.bll.services import CourseraService
from src.core.strategy import ConsoleOutputStrategy, KafkaOutputStrategy

def main():
    print("🚀 Ініціалізація додатку Coursera)\n")
    
    if not os.path.exists(Config.CSV_DATA_PATH):
        print(f"⚠️ Файл {Config.CSV_DATA_PATH} не знайдено.")
        return

    if Config.OUTPUT_STRATEGY.lower() == 'kafka':
        print(f"📡 Активовано: KafkaOutputStrategy (Брокер: {Config.KAFKA_BROKER}, Топік: {Config.KAFKA_TOPIC})")
        output_strategy = KafkaOutputStrategy(Config.KAFKA_BROKER, Config.KAFKA_TOPIC)
    else:
        print("💻 Активовано: ConsoleOutputStrategy")
        output_strategy = ConsoleOutputStrategy()

    # Inversion of Control / Dependency Injection
    repository = SqlAlchemyRepository(Config.DATABASE_URL)
    repository.clear_database()
    
    service = CourseraService(repository, output_strategy)
    service.import_data_from_csv(Config.CSV_DATA_PATH)
    
    print("\n✅ Система готова.")

if __name__ == "__main__":
    main()