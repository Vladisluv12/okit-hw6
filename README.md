# Домашнее задание 6 — статический анализ и CI

Клиент счёта на Python и сервер из материалов задания. Проверки CI запускаются при `push` и `pull_request`. Фактический Markdown-отчёт доступен в сводке и в артефакте `static-analysis-report`. [Успешный запуск GitHub Actions](https://github.com/Vladisluv12/okit-hw6/actions/runs/49102086274)

## Локальный запуск

В корне проекта с Python 3.12 и Java 21 выполните:

```sh
python -m pip install -r requirements-ci.txt
python scripts/provision_java_server.py
python scripts/static_analysis.py
```

Сценарий выполняет Black, Flake8, проверку когнитивной сложности, Pyrefly, Vulture, Bandit и Pytest в заданном порядке. Он сохраняет объединённый вывод и код завершения каждой команды в `static-analysis-report.md`. Если любая команда завершается с ошибкой, сценарий возвращает ненулевой код.

В архиве сдачи JAR-зависимости прилагаются. В клоне репозитория сценарий подготовки загружает их с Maven Central и сверяет SHA-256 по `server/dependencies.lock`. Pytest сам запускает локальный сервер для системных тестов.

Для дополнительного аудита тестов запустите `python scripts/static_analysis.py --audit-tests`. Результат сохраняется в `test-audit-report.md`. Ожидаемые замечания и правки описаны в [аналитическом отчёте](REPORT.md).
