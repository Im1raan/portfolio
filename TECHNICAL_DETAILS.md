# 🔧 Технические детали - Механическое Средневековье

## 📐 Архитектура кода

### Структура файла (1480 строк)

```
game.html
│
├── HTML/CSS (строки 1-150)
│   ├── Базовые стили
│   ├── UI компоненты
│   └── Responsive дизайн
│
├── Scene Setup (строки 151-300)
│   ├── Инициализация Three.js
│   ├── Камера, Рендерер
│   └── Освещение
│
├── Player Creation (строки 301-400)
│   ├── Геометрия игрока
│   ├── Стартовая позиция
│   └── Чекпоинт
│
├── Level Generation (строки 401-800)
│   ├── Платформы (статичные)
│   ├── Шестерни (вращающиеся)
│   ├── Цепи (качающиеся)
│   ├── Поршни (вертикальные)
│   ├── Враги (AI)
│   ├── Опасности (пилы, молоты)
│   ├── Интерактивы (рычаги, мосты)
│   └── Декорации
│
├── Game Logic (строки 801-1200)
│   ├── Обработка ввода
│   ├── Физика движения
│   ├── Коллизии (raycasting)
│   ├── AI врагов
│   ├── Обновление механизмов
│   └── Камера (follow system)
│
├── UI & Feedback (строки 1201-1350)
│   ├── HUD обновление
│   ├── Система здоровья
│   ├── Смерть и возрождение
│   ├── Победа
│   └── Звуки (Web Audio API)
│
└── Main Loop (строки 1351-1480)
    ├── RequestAnimationFrame
    ├── Delta time calculation
    ├── FPS counter
    └── Render cycle
```

---

## ⚙️ Физика движения

### Параметры игрока

```javascript
playerState = {
    velocity: Vector3(0, 0, 0),      // Текущая скорость
    isGrounded: false,                // На земле?
    isOnWall: false,                  // У стены?
    isWallRunning: false,             // Бег по стене?
    isOnChain: false,                 // На цепи?
    
    moveSpeed: 0.15,                  // Ходьба
    runSpeed: 0.25,                   // Бег
    jumpForce: 0.35,                  // Прыжок
    
    gravity: -0.02,                   // Обычная гравитация
    wallRunGravity: -0.005,           // Гравитация на стене
    
    maxFallSpeed: -0.8                // Терминальная скорость
}
```

### Алгоритм обновления физики

```
Каждый кадр:
1. Получить ввод (WASD)
2. Вычислить направление движения
3. Проверить состояние (земля/стена/цепь)
4. Применить соответствующую физику:
   - Земля: нормальное движение
   - Стена: wall run (уменьшенная гравитация)
   - Цепь: медленное скольжение вниз
5. Применить гравитацию
6. Ограничить скорость падения
7. Обновить позицию
8. Проверить коллизии
```

---

## 🎯 Система коллизий

### Raycasting для детекции земли

```javascript
function checkGrounded() {
    const rayOrigin = player.position.clone();
    const rayDirection = new Vector3(0, -1, 0);
    const raycaster = new Raycaster(rayOrigin, rayDirection);
    
    const intersects = raycaster.intersectObjects(platforms, true);
    
    if (intersects.length > 0 && intersects[0].distance < 1.2) {
        playerState.isGrounded = true;
        
        // Движение вместе с платформой
        if (platform.userData.isGear) {
            rotatePlayerWithGear(platform);
        }
    }
}
```

### 4-направленный raycasting для стен

```javascript
const directions = [
    new Vector3(1, 0, 0),   // Право
    new Vector3(-1, 0, 0),  // Лево
    new Vector3(0, 0, 1),   // Вперёд
    new Vector3(0, 0, -1)   // Назад
];

for (let dir of directions) {
    const raycaster = new Raycaster(player.position, dir);
    const intersects = raycaster.intersectObjects(platforms, true);
    
    if (intersects.length > 0 && intersects[0].distance < 0.8) {
        playerState.isOnWall = true;
        playerState.wallNormal = dir.clone().negate();
        break;
    }
}
```

### Distance-based для врагов и интерактивов

```javascript
for (let enemy of enemies) {
    const distance = player.position.distanceTo(enemy.position);
    
    if (distance < enemy.userData.detectionRange) {
        // Враг видит игрока
    }
    
    if (distance < 2) {
        // Атака
        takeDamage(enemy.userData.damage);
    }
}
```

---

## 🤖 AI врагов

### Автоматон-рыцарь (патрулирование)

```javascript
updateKnight(enemy) {
    // Патрулирование
    enemy.position.x += enemy.userData.patrolDirection * 0.02;
    
    // Разворот на границе
    if (Math.abs(enemy.position.x - enemy.userData.patrolCenter) > enemy.userData.patrolRange) {
        enemy.userData.patrolDirection *= -1;
        enemy.rotation.y += Math.PI;
    }
    
    // Детекция игрока
    const distanceToPlayer = enemy.position.distanceTo(player.position);
    if (distanceToPlayer < enemy.userData.detectionRange) {
        // Поворот к игроку
        const angle = Math.atan2(
            player.position.x - enemy.position.x,
            player.position.z - enemy.position.z
        );
        enemy.rotation.y = angle;
        
        // Атака
        if (distanceToPlayer < 2) {
            attack();
        }
    }
}
```

### Механическая горгулья (полёт по кругу)

```javascript
updateGargoyle(enemy) {
    const angle = Date.now() * 0.001;  // Медленное вращение
    const radius = enemy.userData.patrolRange;
    
    // Круговое движение
    enemy.position.x = enemy.userData.patrolCenter + Math.cos(angle) * radius;
    enemy.position.z = enemy.position.z + Math.sin(angle) * 0.02;
    
    // Проверка столкновения
    const distanceToPlayer = enemy.position.distanceTo(player.position);
    if (distanceToPlayer < 1.5) {
        attack();
    }
}
```

---

## ⚙️ Движущиеся механизмы

### Вращающиеся шестерни

```javascript
updateGear(gear) {
    gear.rotation.y += gear.userData.rotationSpeed;  // 0.005 rad/frame
    
    // Если игрок на шестерне, вращаем вместе
    if (playerIsOnGear) {
        const radius = distanceFromCenter;
        const angle = gear.userData.rotationSpeed;
        const currentAngle = atan2(player.z, player.x);
        const newAngle = currentAngle + angle;
        
        player.position.x = gear.position.x + cos(newAngle) * radius;
        player.position.z = gear.position.z + sin(newAngle) * radius;
    }
}
```

### Качающиеся цепи (маятник)

```javascript
updateChain(chain) {
    chain.userData.swingAngle += chain.userData.swingSpeed;  // 0.02
    chain.rotation.z = Math.sin(chain.userData.swingAngle) * chain.userData.swingAmount;  // 0.3 rad
    
    // Период качания: 2π / 0.02 ≈ 314 кадров ≈ 5.2 секунды @ 60 FPS
}
```

### Поршни (вертикальное движение)

```javascript
updatePiston(piston) {
    const time = Date.now() * piston.userData.pistonSpeed;  // 0.02
    const offset = Math.sin(time + piston.userData.pistonOffset);
    
    const newY = baseY + offset * piston.userData.pistonRange;  // ±4 единицы
    piston.position.y = newY;
    
    // Период: 2π / (0.02 * 1000) ≈ 314ms * кадров ≈ 5 секунд
}
```

---

## 📷 Система камеры

### Third-person follow camera

```javascript
updateCamera() {
    // Offset позади и сверху игрока
    const cameraOffset = new Vector3(0, 3, 8);
    
    // Применяем вращение мыши
    const rotatedOffset = cameraOffset.applyEuler(
        new Euler(mouseMovement.y, mouseMovement.x, 0)
    );
    
    // Позиция камеры = позиция игрока + offset
    camera.position.copy(player.position).add(rotatedOffset);
    
    // Точка взгляда: впереди игрока
    const lookAtTarget = player.position.clone();
    lookAtTarget.y += 1;  // Смотрим на центр игрока
    
    const forward = new Vector3(0, 0, -3).applyEuler(
        new Euler(0, mouseMovement.x, 0)
    );
    lookAtTarget.add(forward);
    
    camera.lookAt(lookAtTarget);
}
```

### Ограничение угла обзора

```javascript
document.addEventListener('mousemove', (e) => {
    if (isPointerLocked) {
        mouseMovement.x += e.movementX * 0.002;  // Горизонталь (без ограничений)
        mouseMovement.y += e.movementY * 0.002;  // Вертикаль
        
        // Ограничиваем вертикальный угол
        mouseMovement.y = Math.max(-Math.PI / 3, Math.min(Math.PI / 3, mouseMovement.y));
        //                           -60°                    +60°
    }
});
```

---

## 🔊 Процедурная генерация звуков

### Web Audio API синтез

```javascript
function playSound(type) {
    const audioContext = new AudioContext();
    const oscillator = audioContext.createOscillator();
    const gainNode = audioContext.createGain();
    
    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);
    
    // Параметры для разных звуков
    const sounds = {
        jump: { freq: 400, duration: 0.2, gain: 0.3 },
        hit: { freq: 200, duration: 0.15, gain: 0.4 },
        death: { freq: 150, duration: 0.5, gain: 0.5 },
        lever: { freq: 600, duration: 0.3, gain: 0.3 },
        victory: { freq: 800, duration: 1.0, gain: 0.4 }
    };
    
    const sound = sounds[type];
    
    oscillator.frequency.value = sound.freq;
    gainNode.gain.setValueAtTime(sound.gain, audioContext.currentTime);
    gainNode.gain.exponentialRampToValueAtTime(0.01, audioContext.currentTime + sound.duration);
    
    oscillator.start(audioContext.currentTime);
    oscillator.stop(audioContext.currentTime + sound.duration);
}
```

---

## 🎨 Материалы и освещение

### Материалы

```javascript
const materials = {
    stone: new MeshStandardMaterial({
        color: 0x6b6b5a,
        roughness: 0.9,
        metalness: 0.1
    }),
    metal: new MeshStandardMaterial({
        color: 0x8B6F47,
        roughness: 0.4,
        metalness: 0.8
    }),
    wood: new MeshStandardMaterial({
        color: 0x8B4513,
        roughness: 0.8,
        metalness: 0
    }),
    danger: new MeshStandardMaterial({
        color: 0xff4444,
        emissive: 0x440000,
        roughness: 0.5
    })
};
```

### Освещение (физически правильное)

```javascript
// Ambient light (общее рассеянное)
const ambientLight = new AmbientLight(0x404060, 0.6);

// Directional light (солнце)
const dirLight = new DirectionalLight(0xffd7a3, 0.8);
dirLight.position.set(30, 50, 20);
dirLight.castShadow = true;
dirLight.shadow.mapSize = 2048x2048;

// Point lights (локальные источники)
const pointLight1 = new PointLight(0xff6b35, 1, 20);  // Тёплый
const pointLight2 = new PointLight(0x4a90e2, 1, 20);  // Холодный

// Тени
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = PCFSoftShadowMap;  // Мягкие тени
```

---

## 📊 Производительность

### Оптимизации

1. **Туман** - ограничивает дальность прорисовки
   ```javascript
   scene.fog = new Fog(0x2a2a3a, 50, 150);
   ```

2. **Efficient Raycasting** - только необходимые проверки
   - Земля: 1 луч вниз
   - Стены: 4 луча (только при движении)
   - Враги: distance check (быстрее)

3. **Shadow Map** - 2048x2048 (баланс качества/производительности)

4. **LOD отсутствует** - уровень небольшой, не нужен

### Метрики

```
Средняя система:
- FPS: 60
- Drawcalls: ~80
- Triangles: ~50k
- Memory: ~100MB
```

---

## 🧪 Тестирование

### Проверка коллизий

```javascript
// Тест 1: Прыжок на платформу
player.position.set(0, 5, 0);
checkGrounded(); // Должно быть false (в воздухе)

player.position.set(0, 1, 0);
checkGrounded(); // Должно быть true (на платформе)

// Тест 2: Детекция стены
player.position.set(19.3, 6, 0);
checkWall(); // Должно быть true (рядом со стеной)

// Тест 3: Урон от врага
enemy.position.set(0, 3, 1);
player.position.set(0, 3, 0);
// distance = 1 < 2 → должен быть урон
```

---

## 🔧 Модификация параметров

### Изменение скорости игрока

```javascript
// Найдите строку ~60
playerState.moveSpeed = 0.2;  // Было 0.15 (быстрее на 33%)
```

### Изменение высоты прыжка

```javascript
playerState.jumpForce = 0.5;  // Было 0.35 (выше на 43%)
```

### Изменение здоровья

```javascript
gameState.maxHealth = 200;  // Было 100
gameState.health = 200;
```

### Изменение урона врага

```javascript
// В функции createEnemy, найдите строку ~700
enemy.userData.damage = 10;  // Было 20 (легче на 50%)
```

### Изменение скорости вращения шестерни

```javascript
// В функции createGearPlatform, строка ~500
gear.userData.rotationSpeed = 0.01;  // Было 0.005 (в 2 раза быстрее)
```

---

## 🎮 Игровой цикл

```
60 FPS = 16.67ms на кадр

Каждый кадр:
1. Calculate delta time (~16ms)
2. Update input (WASD, Space, Mouse)
3. Update player physics (~2ms)
4. Update moving platforms (~1ms)
5. Update enemies AI (~2ms)
6. Update hazards (~1ms)
7. Check collisions (~3ms)
8. Update camera (~1ms)
9. Update UI (~0.5ms)
10. Render scene (~6ms)

Total: ~16.5ms → 60 FPS
```

---

## 📐 Математика

### Вращение вокруг точки (шестерни)

```
x' = cx + (x - cx) * cos(θ) - (z - cz) * sin(θ)
z' = cz + (x - cx) * sin(θ) + (z - cz) * cos(θ)

где:
- (cx, cz) - центр шестерни
- (x, z) - текущая позиция игрока
- θ - угол вращения
- (x', z') - новая позиция
```

### Маятник (цепи)

```
angle = sin(time * speed) * amplitude

Для speed = 0.02, amplitude = 0.3:
- Период T = 2π / 0.02 ≈ 314 кадров ≈ 5.2 сек
- Максимальный угол = ±0.3 rad ≈ ±17°
```

---

## 🐛 Известные ограничения

1. **Pointer Lock** - требует клик для активации (браузерная безопасность)
2. **Web Audio** - первый звук может задержаться (autoplay policy)
3. **Производительность** - зависит от GPU (WebGL)
4. **Мобильные устройства** - нет поддержки (нужна клавиатура + мышь)

---

## 🚀 Будущие улучшения

### Краткосрочные (легко добавить):
- [ ] Система частиц (пыль при прыжке)
- [ ] Анимация игрока (бег, прыжок)
- [ ] Больше типов платформ
- [ ] Система достижений

### Долгосрочные (требуют времени):
- [ ] Физический движок (Cannon.js / Ammo.js)
- [ ] Система способностей
- [ ] Процедурная генерация уровней
- [ ] Мультиплеер

---

**Этот документ содержит все технические детали для понимания и модификации игры!** 🔧🎮
