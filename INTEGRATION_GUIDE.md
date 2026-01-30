# 🔗 Интеграция игры в портфолио

Это руководство поможет добавить игру "Механическое Средневековье" в существующее Flask-портфолио.

---

## 📁 Структура файлов

Игра находится в файле: `game.html`

Это **standalone файл** - полностью независимый HTML-документ с встроенными CSS и JavaScript.

---

## 🚀 Способы интеграции

### Вариант 1: Прямая ссылка (Рекомендуется)

Самый простой способ - добавить ссылку на игру в портфолио:

**В `index.html` (или `templates/index.html`):**

```html
<!-- Добавьте новую секцию для игры -->
<section class="main__games games" id="games">
    <h2 class="games__title">МОЯ ИГРА</h2>
    <div class="game-preview">
        <h3>🎮 Механическое Средневековье</h3>
        <p>3D платформер на Three.js с камерой от третьего лица</p>
        <a href="/game" class="game-link">ИГРАТЬ</a>
    </div>
</section>
```

**В `main.py` добавьте маршрут:**

```python
from flask import Flask, render_template, request, send_file

@app.route('/game')
def game():
    return send_file('game.html')
```

### Вариант 2: Iframe (с ограничениями)

Встроить игру в существующую страницу через iframe:

```html
<iframe 
    src="/game.html" 
    width="100%" 
    height="800px" 
    frameborder="0"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
    style="border: 3px solid #8B6F47; border-radius: 10px;"
></iframe>
```

**⚠️ Примечание:** Pointer Lock может не работать в iframe на некоторых браузерах.

### Вариант 3: Отдельная страница в меню

Добавьте новый пункт в навигацию:

```html
<li class="main-list__item list-item">
    <a class="list-item__link" href="/game">ИГРА</a>
</li>
```

---

## 🎨 Стилизация ссылки

Добавьте в `style.css`:

```css
.game-preview {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    margin: 40px auto;
    max-width: 600px;
    color: white;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
}

.game-preview h3 {
    font-size: 28px;
    margin-bottom: 15px;
}

.game-preview p {
    font-size: 16px;
    margin-bottom: 25px;
    opacity: 0.9;
}

.game-link {
    display: inline-block;
    background: #8B6F47;
    color: white;
    padding: 15px 40px;
    text-decoration: none;
    border-radius: 8px;
    font-weight: bold;
    font-size: 18px;
    transition: all 0.3s;
    border: 2px solid #A0826B;
}

.game-link:hover {
    background: #A0826B;
    transform: scale(1.05);
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3);
}
```

---

## 📱 Адаптивность

Игра оптимизирована для десктопов. Для мобильных устройств рекомендуется:

```html
<div class="device-warning" style="display: none;">
    ⚠️ Для лучшего опыта играйте на компьютере с клавиатурой и мышью
</div>

<script>
if (window.innerWidth < 768) {
    document.querySelector('.device-warning').style.display = 'block';
}
</script>
```

---

## 🔒 Безопасность

Игра использует:
- Three.js из CDN (надёжный источник)
- Web Audio API (встроено в браузер)
- Pointer Lock API (безопасно)

**Нет внешних зависимостей** кроме Three.js CDN.

---

## 🎯 Продвинутая интеграция

### Создание отдельного шаблона Flask

**`templates/game_page.html`:**

```html
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Механическое Средневековье</title>
    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: Arial, sans-serif;
        }
        .game-header {
            background: #2a2a3a;
            color: white;
            padding: 20px;
            text-align: center;
        }
        .back-link {
            position: fixed;
            top: 20px;
            left: 20px;
            background: rgba(139, 111, 71, 0.9);
            color: white;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 5px;
            z-index: 10000;
            font-weight: bold;
        }
        .back-link:hover {
            background: rgba(160, 130, 107, 0.9);
        }
    </style>
</head>
<body>
    <a href="/" class="back-link">← Назад в портфолио</a>
    <iframe 
        src="{{ url_for('static', filename='game.html') }}" 
        width="100%" 
        height="100vh" 
        frameborder="0"
        style="display: block;"
    ></iframe>
</body>
</html>
```

**Переместите `game.html` в `static/`:**

```bash
mv game.html static/
```

**В `main.py`:**

```python
@app.route('/game')
def game_page():
    return render_template('game_page.html')
```

---

## 📊 Аналитика

Для отслеживания игроков добавьте счётчик:

**В `main.py`:**

```python
game_plays = 0

@app.route('/game')
def game():
    global game_plays
    game_plays += 1
    print(f"Игра запущена {game_plays} раз(а)")
    return send_file('game.html')

@app.route('/stats')
def stats():
    return f"Игра запущена: {game_plays} раз(а)"
```

---

## 🎮 Демонстрация в портфолио

Создайте красивую карточку в секции SKILLS:

```html
<li class="skills-list__skill skill">
    <div class="game-card">
        <h3>🎮 Механическое Средневековье</h3>
        <p>3D платформер на Three.js</p>
        <ul class="game-features">
            <li>✅ Камера от 3-го лица</li>
            <li>✅ Бег по стенам</li>
            <li>✅ 6 уникальных зон</li>
            <li>✅ Механические враги</li>
            <li>✅ Физика движения</li>
        </ul>
        <a href="/game" class="play-button">ИГРАТЬ СЕЙЧАС</a>
    </div>
</li>
```

**CSS для карточки:**

```css
.game-card {
    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    padding: 25px;
    border-radius: 12px;
    color: white;
    text-align: left;
}

.game-features {
    list-style: none;
    padding: 0;
    margin: 20px 0;
}

.game-features li {
    padding: 8px 0;
    border-bottom: 1px solid rgba(255,255,255,0.2);
}

.play-button {
    display: block;
    background: #8B6F47;
    color: white;
    text-align: center;
    padding: 12px;
    text-decoration: none;
    border-radius: 6px;
    font-weight: bold;
    transition: 0.3s;
}

.play-button:hover {
    background: #A0826B;
    transform: translateY(-2px);
}
```

---

## 🏆 Рекомендации

1. **Создайте скриншоты игры** и добавьте их в портфолио
2. **Запишите видео геймплея** для демонстрации
3. **Добавьте описание технологий**: Three.js, Web Audio API, Raycasting
4. **Укажите сложности разработки**: Физика, коллизии, AI врагов
5. **Поделитесь кодом на GitHub** (если хотите)

---

## 🔧 Примечания

- Игра требует WebGL - убедитесь, что браузер поддерживает
- Лучше всего работает в Chrome/Firefox последних версий
- Для Production рекомендуется скачать Three.js локально (не CDN)
- Pointer Lock требует HTTPS на продакшене (локально работает без)

---

## 📝 Пример полного кода в main.py

```python
from flask import Flask, render_template, request, send_file

app = Flask(__name__)

@app.route('/')
def index():
    button_python = request.args.get('button_python')
    return render_template('index.html', button_python=button_python)

@app.route('/game')
def game():
    """Игра 'Механическое Средневековье'"""
    return send_file('game.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

---

## ✅ Проверка работоспособности

После интеграции:

1. Запустите Flask: `python main.py`
2. Откройте браузер: `http://localhost:5000`
3. Перейдите на: `http://localhost:5000/game`
4. Кликните на игру для активации управления
5. Используйте WASD + Space для проверки

---

Удачи в интеграции! 🚀🎮
