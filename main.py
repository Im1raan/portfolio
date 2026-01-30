#Импорт
from flask import Flask, render_template, request, redirect, send_file



app = Flask(__name__)

#Запуск страницы с контентом
@app.route('/')
def index():
    return render_template('index.html')


#Динамичные скиллы
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    return render_template('index.html', button_python=button_python)


#Игра "Механическое Средневековье"
@app.route('/game')
def game():
    return send_file('game.html')


if __name__ == "__main__":
    app.run(debug=True)