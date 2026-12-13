import argparse
import re
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def module(name: str, *args: str) -> tuple[str, ...]:
    return (sys.executable, "-m", name, *args)


def checks() -> list[tuple[str, tuple[str, ...]]]:
    vulture_paths = ["src"]
    if (ROOT / "vulture_whitelist.py").is_file():
        vulture_paths.append("vulture_whitelist.py")
    return [
        ("Black", module("black", "--check", "--diff", "src", "tests")),
        ("Flake8", module("flake8", "--extend-ignore=CCR001", "src")),
        (
            "Flake8 cognitive complexity",
            module("flake8", "--select=CCR001", "--max-cognitive-complexity=7", "src"),
        ),
        ("Pyrefly", ("pyrefly", "check", "--config", "pyrefly.toml")),
        ("Vulture", module("vulture", *vulture_paths)),
        ("Bandit", module("bandit", "-r", "src")),
        ("Pytest", module("pytest", "-q")),
    ]


def run_report(
    commands: list[tuple[str, tuple[str, ...]]], filename: str, title: str
) -> int:
    rows = []
    details = []
    for name, command in commands:
        display_command = shlex.join(command)
        try:
            result = subprocess.run(
                command,
                cwd=ROOT,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
            status, output = result.returncode, result.stdout
        except OSError as error:
            status, output = 127, str(error)

        print(f"\n{name} (exit {status})\n$ {display_command}\n{output}", flush=True)
        rows.append((name, status))
        fence_length = max(
            (len(ticks) + 1 for ticks in re.findall(r"`+", output)), default=3
        )
        fence = "`" * max(3, fence_length)
        details.append(
            f"## {name}\n\n"
            f"{fence}text\n$ {display_command}\n{output.rstrip()}\n{fence}\n"
        )

    summary = "\n".join(f"| {name} | {status} |" for name, status in rows)
    report = (
        f"# {title}\n\n"
        f"| Check | Exit code |\n| --- | ---: |\n{summary}\n\n" + "\n".join(details)
    )
    (ROOT / filename).write_text(report, encoding="utf-8")
    return int(any(status != 0 for _, status in rows))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the homework checks in order and record their complete output."
    )
    parser.add_argument("--audit-tests", action="store_true")
    args = parser.parse_args()
    if args.audit_tests:
        return run_report(
            [
                ("Vulture on tests", module("vulture", "tests")),
                ("Bandit on tests", module("bandit", "-r", "tests")),
            ],
            "test-audit-report.md",
            "Supplemental test audit",
        )
    return run_report(
        checks(), "static-analysis-report.md", "Static analysis and tests"
    )


if __name__ == "__main__":
    sys.exit(main())
