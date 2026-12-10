from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    # Получаем текущее время сервера
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Передаем переменную current_time в шаблон index.html
    return render_template('index.html', current_time=now)

if __name__ == '__main__':
    app.run(debug=True)
