
# Video Reports CLI

## 1. Описание

Тестовое задание для Workmate. CLI-приложение для обработки CSV-файлов с метриками видео и формирования отчетов по ним.

Отчет `clickbait` показывает видео со следующими параметрами:

- `ctr > 15`
- `retention_rate < 40`

Отчет строится сразу по всем переданным CSV-файлам и выводится в консоль в виде таблицы.

---

## 2. Описание файлов

- `main.py` - точка входа в приложение
- `cli.py` - парсинг аргументов командной строки
- `data_loader.py` - чтение и загрузка данных из CSV-файлов
- `report.py` - формирование отчетов и таблицы
- `tests/` - тесты

---

## 3. Работа

![run](run.jpg)

---

## 4. Как запустить

### Создать venv

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Установить зависимости

```bash
pip install -r requirements.txt
```

### Запустить приложение

```bash
python main.py --files stats1.csv stats2.csv --report clickbait
```

---

## 5. Тесты

### Запуск тестов

```bash
pytest
```

### Запуск тестов с покрытием

```bash
pytest --cov=cli --cov=data_loader --cov=report --cov=main --cov-report=term-missing
```
