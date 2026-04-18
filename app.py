from flask import Flask, jsonify, request, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # CORS для frontend-backend

# Хранилище ответов (в памяти; для продакшена — база данных)
answers_storage = []

# Вопросы анкеты
questions = [
    {
        "id": 1,
        "question": "Как вас зовут?",
        "type": "text"
    },
    {
        "id": 2,
        "question": "Сколько вам лет?",
        "type": "number"
    },
    {
        "id": 3,
        "question": "Какой ваш любимый язык программирования?",
        "type": "select",
        "options": ["Python", "JavaScript", "Java", "C#", "1C", "PHP", "Другой"]
    },
    {
        "id": 4,
        "question": "Нравится ли вам работать с Flask?",
        "type": "radio",
        "options": ["Да", "Нет", "Не знаю"]
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/questions', methods=['GET'])
def get_questions():
    return jsonify(questions)

@app.route('/answers', methods=['POST'])
def save_answers():
    data = request.json
    answers_storage.append(data)
    print(f"Получены ответы: {data}")  # Отладка в консоль
    return jsonify({"status": "success", "message": "Ответы сохранены"})

@app.route('/answers', methods=['GET'])
def get_answers():
    return jsonify({"answers": answers_storage, "count": len(answers_storage)})

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    return response

if __name__ == '__main__':
    print("Сервер запускается на http://localhost:8080")
    app.run(debug=True, port=8080, host='127.0.0.1')