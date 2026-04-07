import os
from src.core.config import Config
from src.dal.repository import SqlAlchemyRepository
from src.bll.services import CourseraService

def main():
    print("🚀 Ініціалізація додатку Coursera\n")

    # Перевірка наявності файлу
    if not os.path.exists(Config.CSV_DATA_PATH):
        print(f"⚠️ Файл {Config.CSV_DATA_PATH} не знайдено.")
        return

    # Inversion of Control / Dependency Injection
    repository = SqlAlchemyRepository(Config.DATABASE_URL)
    
    repository.clear_database()

    service = CourseraService(repository)

    service.import_data_from_csv(Config.CSV_DATA_PATH)
    
    print("\n✅ Система готова.")

if __name__ == "__main__":
    main()