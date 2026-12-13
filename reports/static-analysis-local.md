# Local run before GitHub publication

| Check | Exit code |
| --- | ---: |
| Black | 0 |
| Flake8 | 0 |
| Flake8 cognitive complexity | 0 |
| Pyrefly | 127 |
| Vulture | 0 |
| Bandit | 0 |
| Pytest | 0 |

## Black

```text
$ python -m black --check --diff src tests
All done! ✨ 🍰 ✨
17 files would be left unchanged.
```

## Flake8

```text
$ python -m flake8 --extend-ignore=CCR001 src

```

## Flake8 cognitive complexity

```text
$ python -m flake8 --select=CCR001 --max-cognitive-complexity=7 src

```

## Pyrefly

```text
$ pyrefly check --config pyrefly.toml
[WinError 2] Не удается найти указанный файл
```

## Vulture

```text
$ python -m vulture src vulture_whitelist.py

```

## Bandit

```text
$ python -m bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-13 10:45:34.840221

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 554
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
```

## Pytest

```text
$ python -m pytest -q
........................................................................ [ 94%]
....                                                                     [100%]
76 passed in 16.71s
```
