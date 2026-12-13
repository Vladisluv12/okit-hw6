# Static analysis and tests

| Check | Exit code |
| --- | ---: |
| Black | 0 |
| Flake8 | 0 |
| Flake8 cognitive complexity | 0 |
| Pyrefly | 0 |
| Vulture | 0 |
| Bandit | 0 |
| Pytest | 0 |

## Black

```text
$ /opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m black --check --diff src tests
All done! ✨ 🍰 ✨
17 files would be left unchanged.
```

## Flake8

```text
$ /opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m flake8 --extend-ignore=CCR001 src
```

## Flake8 cognitive complexity

```text
$ /opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m flake8 --select=CCR001 --max-cognitive-complexity=7 src
```

## Pyrefly

```text
$ pyrefly check --config pyrefly.toml
 INFO Checking project configured at `/home/runner/work/okit-hw6/okit-hw6/pyrefly.toml`
 INFO 0 errors (1 warning not shown)
```

## Vulture

```text
$ /opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m vulture src vulture_whitelist.py
```

## Bandit

```text
$ /opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-13 11:09:08.978088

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
$ /opt/hostedtoolcache/Python/3.12.16/x64/bin/python -m pytest -q
........................................................................ [ 94%]
....                                                                     [100%]
76 passed in 9.66s
```
