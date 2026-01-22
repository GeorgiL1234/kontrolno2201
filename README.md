# Design Patterns Project

Този проект съдържа:
1. GitHub Actions CI/CD pipeline
2. Описание на дизайн шаблони
3. Имплементация на Strategy Pattern в Python

## Структура на проекта

```
.
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions workflow
├── strategy_pattern.py         # Имплементация на Strategy Pattern
├── tests/
│   └── test_strategy_pattern.py # Unit тестове
├── design-patterns.md          # Описание на дизайн шаблони
├── requirements.txt            # Python зависимости
├── Dockerfile                  # Docker конфигурация
└── README.md                   # Този файл
```

## Strategy Pattern

Имплементацията демонстрира Strategy Pattern с различни алгоритми за сортиране:
- **BubbleSortStrategy**: Bubble Sort алгоритъм
- **QuickSortStrategy**: Quick Sort алгоритъм
- **MergeSortStrategy**: Merge Sort алгоритъм

### Използване

```python
from strategy_pattern import Sorter, QuickSortStrategy

# Създаване на sorter с конкретна стратегия
sorter = Sorter(QuickSortStrategy())

# Сортиране на данни
data = [64, 34, 25, 12, 22, 11, 90, 5]
sorted_data = sorter.sort(data)

# Промяна на стратегията по време на изпълнение
sorter.set_strategy(BubbleSortStrategy())
sorted_data = sorter.sort(data)
```

### Стартиране

```bash
# Инсталиране на зависимостите
pip install -r requirements.txt

# Стартиране на приложението
python strategy_pattern.py

# Пускане на тестовете
pytest tests/

# Пускане на linter
flake8 .
```

## Docker

```bash
# Build на Docker image
docker build -t strategy-pattern-app .

# Стартиране на контейнера
docker run strategy-pattern-app
```

## GitHub Actions

CI/CD pipeline-ът автоматично:
- Прави checkout на кода
- Инсталира зависимостите
- Пуска тестове и linter (flake8) паралелно
- Прави Docker build
