import csv
from typing import List, Dict, Any
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.dal.interfaces import IDataRepository
from src.dal.models import Base, Specialization
from src.core.config import Config

class SqlAlchemyRepository(IDataRepository):
    def __init__(self, db_url: str = Config.DATABASE_URL):
        self.engine = create_engine(db_url)
        self.Session = sessionmaker(bind=self.engine)
        Base.metadata.create_all(self.engine)

    def read_raw_data_from_csv(self, file_path: str) -> List[Dict[str, Any]]:
        raw_data = []
        try:
            with open(file_path, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    raw_data.append(row)
            return raw_data
        except FileNotFoundError:
            print(f"❌ Файл {file_path} не знайдено!")
            return []

    def save_entities(self, entities: List[Any]) -> None:
        session = self.Session()
        try:
            session.add_all(entities)
            session.commit()
            print(f"✅ Успішно збережено {len(entities)} об'єктів у БД.")
        except Exception as e:
            session.rollback()
            print(f"❌ Помилка при збереженні в БД: {e}")
        finally:
            session.close()

    def get_all_specializations(self) -> List[Specialization]:
        session = self.Session()
        specs = session.query(Specialization).all()
        session.expunge_all() 
        session.close()
        return specs

    def clear_database(self) -> None:
        Base.metadata.drop_all(self.engine)
        Base.metadata.create_all(self.engine)
        print("🧹 Базу даних очищено.")

    def get_specialization_by_id(self, spec_id: int) -> Specialization:
        session = self.Session()
        spec = session.query(Specialization).filter_by(id=spec_id).first()
        if spec:
            session.expunge(spec)
        session.close()
        return spec

    def add_specialization(self, title: str, rating: float) -> None:
        session = self.Session()
        try:
            new_spec = Specialization(title=title, rating=rating)
            session.add(new_spec)
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"❌ Помилка додавання: {e}")
        finally:
            session.close()

    def update_specialization(self, spec_id: int, title: str, rating: float) -> None:
        session = self.Session()
        try:
            spec = session.query(Specialization).filter_by(id=spec_id).first()
            if spec:
                spec.title = title
                spec.rating = rating
                session.commit()
        except Exception as e:
            session.rollback()
            print(f"❌ Помилка оновлення: {e}")
        finally:
            session.close()

    def delete_specialization(self, spec_id: int) -> None:
        session = self.Session()
        try:
            spec = session.query(Specialization).filter_by(id=spec_id).first()
            if spec:
                session.delete(spec)
                session.commit()
        except Exception as e:
            session.rollback()
            print(f"❌ Помилка видалення: {e}")
        finally:
            session.close()