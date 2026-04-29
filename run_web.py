from src.web.controllers import app

if __name__ == "__main__":
    print("🚀 Запуск веб-сервера MVC для Coursera...")
    print("🌐 Відкрийте у браузері: http://127.0.0.1:5000")
    app.run(debug=True)