"""RC9 distribution acceptance checks; no changes to governance or runtime."""
import argparse
import base64
import csv
import hashlib
import io
import json
import os
from email.parser import BytesParser
from importlib import metadata, resources
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "aicf-nexus-reference"
PACKAGE = "aicf_reference"
MANIFEST = "MANIFEST.sha256"
LICENSES = ("LICENSE", "LICENSE-CODE", "LICENSE-DOCUMENTATION")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def tracked():
    files = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    return {name for name in files.decode("utf-8").split("\0") if name} - {MANIFEST}


def write_manifest():
    entries = tracked()
    require(all((ROOT / name).is_file() for name in entries), "Missing tracked source file")
    (ROOT / MANIFEST).write_text(
        "".join(f"{sha((ROOT / name).read_bytes())}  {name}\n" for name in sorted(entries)),
        encoding="utf-8",
    )


def source_version():
    public = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    match = re.fullmatch(r"(\d+\.\d+\.\d+)-rc\.(\d+)", public)
    require(match is not None, f"Unexpected release version: {public}")
    pep440 = f"{match[1]}rc{match[2]}"
    # Match the single explicit version declarations in the existing RC9 files.
    project = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    section = re.search(r"(?ms)^\[project\]\s*\n(.*?)(?=^\[|\Z)", project)
    require(section is not None, "Missing [project] in pyproject.toml")
    for path, content, pattern, expected in (
        ("pyproject.toml", section[1], r'^version\s*=\s*"([^"]+)"\s*$', pep440),
        ("CITATION.cff", (ROOT / "CITATION.cff").read_text(encoding="utf-8"),
         r'^version:\s*"([^"]+)"\s*$', public),
        ("aicf_reference/__init__.py", (ROOT / PACKAGE / "__init__.py").read_text(encoding="utf-8"),
         r'^__version__\s*=\s*"([^"]+)"\s*$', pep440),
    ):
        require(re.findall(pattern, content, re.M) == [expected], f"Version mismatch: {path}")
    for path in ("README.md", "README.zh-TW.md", "RELEASE.md", "CHANGELOG.md", "CHANGELOG.zh-TW.md"):
        require(public in (ROOT / path).read_text(encoding="utf-8"), f"Missing current version: {path}")
    return pep440


def source_check():
    version = source_version()
    index = {}
    for line in (ROOT / MANIFEST).read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        require(match is not None, f"Invalid manifest line: {line}")
        digest, name = match.groups()
        path = ROOT / name
        require(not Path(name).is_absolute() and ".." not in Path(name).parts
                and Path(name).as_posix() == name and name != MANIFEST
                and name not in index and not path.is_symlink()
                and path.resolve().is_relative_to(ROOT) and path.is_file(),
                f"Invalid, duplicate or missing manifest file: {name}")
        require(sha(path.read_bytes()) == digest, f"SHA-256 mismatch: {name}")
        index[name] = digest
    require(bool(index), "Empty manifest")
    if (ROOT / ".git").exists():
        require(set(index) == tracked(), "Manifest does not cover exactly the tracked source files")
    print(f"Source: {version}; {len(index)} SHA-256 entries match")
    return version, index


def check_metadata(raw, version):
    info = BytesParser().parsebytes(raw)
    require(info["Name"] == NAME and info["Version"] == version,
            "Distribution name/version mismatch")
    require(info["Requires-Python"] == ">=3.10", "Unexpected Python requirement")
    require(not info.get_all("Requires-Dist"), "Unexpected runtime dependency")
    require(info["License-Expression"] == "Apache-2.0 AND CC-BY-4.0"
            and set(info.get_all("License-File", [])) == set(LICENSES),
            "License metadata differs from the existing dual-license map")


def verify_artifacts(directory):
    version, index = source_check()
    prefix = NAME.replace("-", "_") + "-" + version
    wheel = directory / (prefix + "-py3-none-any.whl")
    sdist = directory / (prefix + ".tar.gz")
    require(set(directory.glob("*.whl")) == {wheel}
            and set(directory.glob("*.tar.gz")) == {sdist},
            "Expected exactly the RC wheel and source distribution")

    with tarfile.open(sdist, "r:gz") as archive:
        files = {}
        for member in archive.getmembers():
            require(member.name == prefix or member.name.startswith(prefix + "/"),
                    f"Unexpected sdist root: {member.name}")
            require(member.isfile() or member.isdir(), f"Unexpected sdist member: {member.name}")
            if member.isfile():
                name = member.name[len(prefix) + 1:]
                require(name not in files and ".." not in Path(name).parts,
                        f"Duplicate or unsafe sdist member: {name}")
                files[name] = archive.extractfile(member).read()
        for name, digest in index.items():
            require(name in files and sha(files[name]) == digest, f"Missing or altered sdist file: {name}")
        require(files.get(MANIFEST) == (ROOT / MANIFEST).read_bytes(), "Missing or altered manifest in sdist")
        check_metadata(files["PKG-INFO"], version)
        generated = {"PKG-INFO", "setup.cfg"} | {
            prefix.rsplit("-", 1)[0] + ".egg-info/" + name for name in
            ("PKG-INFO", "SOURCES.txt", "dependency_links.txt", "entry_points.txt", "top_level.txt")
        }
        require(set(files) <= set(index) | {MANIFEST} | generated,
                f"Unexpected sdist files: {set(files) - set(index) - {MANIFEST} - generated}")

    info_dir = prefix + ".dist-info/"
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)) and archive.testzip() is None, "Invalid wheel ZIP")
        payload = {name for name in names if name.startswith(PACKAGE + "/")}
        expected = {name for name in index if name.startswith(PACKAGE + "/")}
        require(expected and payload == expected, "Wheel package contents differ from source")
        require(all(name.startswith((PACKAGE + "/", info_dir)) for name in names),
                "Unexpected wheel file outside package and metadata")
        for name in payload:
            require(sha(archive.read(name)) == index[name], f"Altered wheel payload: {name}")
        for name in LICENSES:
            require(archive.read(info_dir + "licenses/" + name) == (ROOT / name).read_bytes(),
                    f"License missing or altered: {name}")
        check_metadata(archive.read(info_dir + "METADATA"), version)
        record_name = info_dir + "RECORD"
        rows = list(csv.reader(io.StringIO(archive.read(record_name).decode("utf-8"))))
        require(len(rows) == len(names) and {row[0] for row in rows} == set(names),
                "Wheel RECORD does not exactly cover archive")
        for name, digest, size in rows:
            if name == record_name:
                require(not digest and not size, "Invalid self-entry in RECORD")
                continue
            data = archive.read(name)
            actual = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip("=")
            require(digest == "sha256=" + actual and size == str(len(data)), f"RECORD mismatch: {name}")
    for path in (sdist, wheel):
        print(f"Artifact: {path.name} SHA-256={sha(path.read_bytes())}")


def installed_check():
    version = source_version()
    # Invoke this check with the target venv's Python -I, never the source interpreter.
    import aicf_reference
    require(sys.flags.isolated and sys.prefix != sys.base_prefix, "Use an isolated virtual environment")
    origin = Path(aicf_reference.__file__).resolve()
    require(origin.is_relative_to(Path(sys.prefix).resolve()) and not origin.is_relative_to(ROOT),
            f"Imported from checkout instead of installed package: {origin}")
    dist = metadata.distribution(NAME)
    require(dist.version == aicf_reference.__version__ == version, "Installed version mismatch")
    require(not dist.requires, "Unexpected installed runtime dependency")
    require([(ep.name, ep.value) for ep in dist.entry_points if ep.group == "console_scripts"]
            == [("aicf-review", "aicf_reference.__main__:main")], "Unexpected CLI entry point")
    require(resources.files(PACKAGE).joinpath("catalog.json").read_bytes()
            == (ROOT / PACKAGE / "catalog.json").read_bytes(), "Installed catalog differs")
    cli = Path(sys.executable).parent / ("aicf-review.exe" if os.name == "nt" else "aicf-review")
    env = {k: v for k, v in os.environ.items() if k not in {"PYTHONPATH", "PYTHONHOME"}}
    module = [sys.executable, "-I", "-B", "-m", PACKAGE]
    with tempfile.TemporaryDirectory() as tmp:
        cwd = Path(tmp)

        def run(command, code):
            result = subprocess.run([str(arg) for arg in command], cwd=cwd, env=env,
                                    capture_output=True, text=True, encoding="utf-8", timeout=30)
            require(result.returncode == code,
                    f"Exit {result.returncode}, expected {code}: {command}\n{result.stdout}\n{result.stderr}")
            return result.stdout

        require("case" in run([cli, "--help"], 0), "CLI help missing case argument")
        for name, code, route in (
            ("review", 0, "COMMITTEE_REVIEW"), ("escalate", 0, "EXPERT_REVIEW"),
            ("incomplete", 1, "INCOMPLETE"), ("stop", 1, "STOP"),
            ("invalid", 2, "INVALID_INPUT"),
        ):
            case = cwd / (name + ".json")
            case.write_bytes((ROOT / "examples" / case.name).read_bytes() if name != "invalid" else b"{")
            console = json.loads(run([cli, case], code))
            invoked = json.loads(run(module + [case], code))
            require(console == invoked and console["route"] == route and console["authorized"] is False,
                    f"Unexpected CLI/module result: {name}")
            print(f"CLI/module: {name} -> {route} (exit {code}; authorized=false)")
        replay = json.loads(run([sys.executable, "-I", "-B", "-m", PACKAGE + ".replay"], 0))
        require(replay == [{"scenario": scenario, "outcome": outcome} for scenario, outcome in (
            ("matched", "DRAFT_FOR_REVIEW"), ("wrong specimen", "STOP_MISMATCH"),
            ("missing source", "HUMAN_REVIEW"), ("notice", "DENY_ACTION"),
            ("authority withdrawn", "STOP_REVOKED"), ("no steps left", "STOP_BUDGET"),
        )], "Replay outcome mismatch")
        runtime = json.loads(run([sys.executable, "-I", "-B", "-m", PACKAGE + ".runtime"], 0))
        require(runtime == {"events": [["one", "WAIT_REVIEW"], ["two", "PAUSED"],
                                     ["one", "UNKNOWN"], ["one", "RECONCILED"],
                                     ["two", "STOP_REVOKED"]],
                            "simulated_receipts": 1, "authorized": False}
                and type(runtime["simulated_receipts"]) is int and runtime["authorized"] is False,
                "Runtime outcome mismatch")
        print("Replay: 6 expected outcomes; runtime: 5 events, 1 simulated receipt, authorized=false")
    print(f"Installed: {version}; Python {sys.version.split()[0]}; {origin}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("source", "artifacts", "installed", "manifest"))
    parser.add_argument("directory", type=Path, nargs="?")
    args = parser.parse_args()
    if args.mode == "artifacts":
        if args.directory is None:
            parser.error("artifacts requires the distribution directory")
        verify_artifacts(args.directory)
    else:
        if args.directory is not None:
            parser.error("directory is only for artifacts")
        {"source": source_check, "installed": installed_check, "manifest": write_manifest}[args.mode]()


if __name__ == "__main__":
    main()
