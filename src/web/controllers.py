from flask import Flask, render_template, request, redirect, url_for
from src.core.config import Config
from src.dal.repository import SqlAlchemyRepository
from src.bll.services import CourseraService

app = Flask(__name__)

repository = SqlAlchemyRepository(Config.DATABASE_URL)
service = CourseraService(repository)

@app.route('/')
def index():
    """Контролер для відображення списку всіх спеціалізацій."""
    specs = service.get_all_specializations()
    return render_template('index.html', specializations=specs)

@app.route('/add', methods=['GET', 'POST'])
def add_specialization():
    """Контролер для додавання нової спеціалізації."""
    if request.method == 'POST':
        title = request.form['title']
        rating = float(request.form['rating'])
        service.create_specialization(title, rating)
        return redirect(url_for('index'))
    return render_template('form.html', action="Додати", spec=None)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_specialization(id):
    """Контролер для редагування існуючої спеціалізації."""
    spec = service.get_specialization_by_id(id)
    if not spec:
        return redirect(url_for('index'))

    if request.method == 'POST':
        title = request.form['title']
        rating = float(request.form['rating'])
        service.update_specialization(id, title, rating)
        return redirect(url_for('index'))
    
    return render_template('form.html', action="Редагувати", spec=spec)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_specialization(id):
    """Контролер для видалення спеціалізації."""
    service.delete_specialization(id)
    return redirect(url_for('index'))