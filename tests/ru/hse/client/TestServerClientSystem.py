import os
import re
import time
from pathlib import Path
from shutil import copy2
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(log_path: Path, process: Popen[str]) -> str:
    deadline = time.monotonic() + 25
    while time.monotonic() < deadline and process.poll() is None:
        output = log_path.read_text(encoding="utf-8", errors="replace")
        port = re.search(r"Listening on http://localhost:(\d+)/", output)
        if port and "Server is running on http://localhost:0" in output:
            return f"http://127.0.0.1:{port.group(1)}"
        time.sleep(0.1)
    output = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Java test server did not become ready:\n{output}")


@pytest.fixture(scope="module")
def server_for_tests(tmp_path_factory):
    server_url = os.getenv("SERVER_URL")
    if server_url:
        yield server_url
        return

    project_root = Path(__file__).resolve().parents[4]
    server_dir = tmp_path_factory.mktemp("java-server")
    for jar_path in (project_root / "server").glob("*.jar"):
        copy2(jar_path, server_dir)

    log_path = server_dir / "server.log"
    with log_path.open("w", encoding="utf-8") as log, Popen(
        ["java", "-jar", "HomeTask04Java.jar", "0"],
        cwd=server_dir,
        stdin=PIPE,
        stdout=log,
        stderr=STDOUT,
        text=True,
    ) as process:
        try:
            yield _wait_for_server(log_path, process)
        finally:
            try:
                process.communicate("stop\n", timeout=5)
            except TimeoutExpired:
                process.terminate()
                try:
                    process.wait(timeout=3)
                except TimeoutExpired:
                    process.kill()
                    process.wait()


class TestServerClientSystem:
    def test_client_register_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"register_{uuid4().hex}"
        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_for_tests):
        client = Client(server_for_tests, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert account is not None
        assert client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)
