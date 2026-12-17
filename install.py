"""Instala los skills públicos sin sustituir archivos personales."""
import hashlib
import os
import shutil
import sys
import tempfile
from pathlib import Path

repo = Path(__file__).resolve().parent
home = Path.home()
store = home / ".local/share/varela-skills"
names = dict(line.split() for line in (repo / "nombres.tsv").read_text().splitlines())
targets = [Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude") / "skills",
           home / ".agents/skills", home / ".gemini/config/skills"]
selected = [names.get(arg, arg) for arg in sys.argv[1:]] or list(names.values())
for name in selected:
    if name not in names.values():
        sys.exit("Skill desconocido: " + name)

def fingerprint(root):
    result = hashlib.sha256()
    for item in sorted(root.rglob("*")):
        result.update(str(item.relative_to(root)).encode() + b"\0")
        if item.is_symlink():
            result.update(b"link\0" + os.fsencode(os.readlink(item)) + b"\0")
        elif item.is_dir():
            result.update(b"dir\0")
        else:
            result.update(b"file\0" + hashlib.sha256(item.read_bytes()).digest())
    return result.hexdigest()

for name in dict.fromkeys(selected):
    source = repo / "skills" / name
    digest = fingerprint(source)
    versions = store / name
    versions.mkdir(parents=True, exist_ok=True)
    version = versions / digest
    if not version.exists():
        with tempfile.TemporaryDirectory(dir=versions) as work:
            staged = Path(work) / "skill"
            shutil.copytree(source, staged)
            try:
                staged.rename(version)
            except OSError:
                if not version.is_dir():
                    raise
    if fingerprint(version) != digest:
        print("Se conserva el skill modificado en", version, file=sys.stderr)
        continue
    for directory in dict.fromkeys(targets):
        directory.mkdir(parents=True, exist_ok=True)
        entry = directory / name
        if entry.is_symlink():
            previous = Path(os.readlink(entry))
            if previous == version:
                continue
            if previous.parent != versions or not previous.is_dir() or fingerprint(previous) != previous.name:
                print("Se conserva el enlace personal", entry, file=sys.stderr)
                continue
            with tempfile.TemporaryDirectory(dir=directory) as work:
                link = Path(work) / "nuevo"
                link.symlink_to(version)
                os.replace(link, entry)
        elif entry.exists():
            print("Se conserva el skill personal", entry, file=sys.stderr)
        else:
            try:
                entry.symlink_to(version)
            except FileExistsError:
                print("Se conserva la entrada existente", entry, file=sys.stderr)
    print("Procesado:", name)
