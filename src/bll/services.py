from typing import List, Optional
from datetime import datetime
from src.dal.interfaces import IDataRepository
from src.dal.models import Specialization, Course, Week, Instructor, Review
from src.core.strategy import IOutputStrategy, ConsoleOutputStrategy

class CourseraService:
    def __init__(self, repository: IDataRepository, output_strategy: IOutputStrategy = None):
        self._repository = repository
        # Якщо стратегію не передали, за замовчуванням використовуємо консоль
        self._output_strategy = output_strategy or ConsoleOutputStrategy()

    def get_all_specializations(self) -> List[Specialization]:
        return self._repository.get_all_specializations()

    def import_data_from_csv(self, file_path: str):
        raw_rows = self._repository.read_raw_data_from_csv(file_path)
        if not raw_rows:
            self._output_strategy.output("❌ Немає даних для обробки або файл не знайдено.")
            return

        # Кеш для всіх сутностей, щоб уникати дублікатів
        specs_cache = {}
        courses_cache = {}
        instructors_cache = {}
        weeks_cache = {}
        entities_to_save = []

        self._output_strategy.output(f"🔄 Початок обробки {len(raw_rows)} рядків...")

        for i, row in enumerate(raw_rows):
            # 1. Specialization
            spec_title = row['spec_title']
            if spec_title not in specs_cache:
                spec = Specialization(title=spec_title, rating=float(row['spec_rating']))
                specs_cache[spec_title] = spec
                entities_to_save.append(spec)
                # Використовуємо стратегію для логування подій парсингу
                self._output_strategy.output(f"[Рядок {i+1}] Знайдена нова спеціалізація: {spec_title}")

            current_spec = specs_cache[spec_title]

            # 2. Instructor
            instr_key = f"{spec_title}_{row['instructor_name']}"
            if instr_key not in instructors_cache:
                instructor = Instructor(
                    full_name=row['instructor_name'],
                    expertise=row['instructor_expertise'],
                    specialization=current_spec
                )
                instructors_cache[instr_key] = instructor
                entities_to_save.append(instructor)

            # 3. Course
            course_name = row['course_name']
            course_key = f"{spec_title}_{course_name}"
            if course_key not in courses_cache:
                course = Course(
                    name=course_name,
                    final_deadline=datetime.fromisoformat(row['course_final_deadline']),
                    specialization=current_spec
                )
                courses_cache[course_key] = course
                entities_to_save.append(course)

            current_course = courses_cache[course_key]

            # 4. Week
            week_num = int(row['week_number'])
            week_key = f"{course_key}_week_{week_num}"
            if week_key not in weeks_cache:
                week = Week(
                    week_number=week_num,
                    soft_deadline=datetime.fromisoformat(row['week_soft_deadline']),
                    hard_deadline=datetime.fromisoformat(row['week_hard_deadline']),
                    course=current_course
                )
                weeks_cache[week_key] = week
                entities_to_save.append(week)

            # 5. Review
            review = Review(
                author=row['review_author'],
                rating=int(row['review_rating']),
                text=row['review_text'],
                specialization=current_spec
            )
            entities_to_save.append(review)

        self._repository.save_entities(entities_to_save)
        self._output_strategy.output("🚀 Бізнес-логіка: Обробка та збереження завершено.")

    def get_specialization_by_id(self, spec_id: int) -> Specialization:
        return self._repository.get_specialization_by_id(spec_id)

    def create_specialization(self, title: str, rating: float):
        if float(rating) < 0 or float(rating) > 5:
            raise ValueError("Рейтинг має бути від 0 до 5")
        self._repository.add_specialization(title, rating)
        self._output_strategy.output(f"Створено нову спеціалізацію вручну: {title}")

    def update_specialization(self, spec_id: int, title: str, rating: float):
        if float(rating) < 0 or float(rating) > 5:
            raise ValueError("Рейтинг має бути від 0 до 5")
        self._repository.update_specialization(spec_id, title, rating)
        self._output_strategy.output(f"Оновлено спеціалізацію ID={spec_id}")

    def delete_specialization(self, spec_id: int):
        self._repository.delete_specialization(spec_id)
        self._output_strategy.output(f"Видалено спеціалізацію ID={spec_id}")