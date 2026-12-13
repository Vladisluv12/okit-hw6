from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

MAVEN_CENTRAL = "https://repo.maven.apache.org/maven2"
SERVER_DIR = Path(__file__).resolve().parents[1] / "server"


def provision(server_dir: Path) -> int:
    lock_file = server_dir / "dependencies.lock"
    verified = 0
    for line in lock_file.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue

        coordinates, expected = line.split()
        group, artifact, version = coordinates.split(":")
        destination = server_dir / f"{artifact}-{version}.jar"
        if (
            destination.is_file()
            and sha256(destination.read_bytes()).hexdigest() == expected
        ):
            verified += 1
            continue

        group_path = group.replace(".", "/")
        url = f"{MAVEN_CENTRAL}/{group_path}/{artifact}/{version}/{destination.name}"
        with urlopen(url, timeout=30) as response:
            data = response.read()
        if sha256(data).hexdigest() != expected:
            raise RuntimeError(f"SHA-256 mismatch for {coordinates}: {url}")

        with TemporaryDirectory(dir=server_dir) as temporary_dir:
            downloaded = Path(temporary_dir) / destination.name
            downloaded.write_bytes(data)
            downloaded.replace(destination)
        verified += 1

    return verified


if __name__ == "__main__":
    print(f"Verified {provision(SERVER_DIR)} Java server dependencies")
