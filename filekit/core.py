import logging
import shutil
from pathlib import Path
from datetime import datetime
import pandas as pd

logger = logging.getLogger('filekit')
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)


def ensure_unique_path(path: Path) -> Path:
    """Return a non-existing path by adding (1), (2), etc."""
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    parent = path.parent
    i = 1
    while True:
        new_path = parent / f"{stem}_{i}{suffix}"
        if not new_path.exists():
            return new_path
        i += 1


def backup_file(path: Path):
    """Create backup in .bak folder"""
    bak_dir = path.parent / '.bak'
    bak_dir.mkdir(exist_ok=True)
    backup_path = bak_dir / path.name
    backup_path = ensure_unique_path(backup_path)
    shutil.copy2(path, backup_path)
    logger.info(f"Backup created: {backup_path}")


def organize_by_extension(folder: Path, dry_run=False):
    folder = folder.resolve()
    for file in folder.iterdir():
        if file.is_file():
            ext = file.suffix.lower() or 'no_extension'
            target_dir = folder / ext[1:] if ext.startswith('.') else folder / ext
            target_dir.mkdir(exist_ok=True)
            dest = target_dir / file.name
            dest = ensure_unique_path(dest)
            if dry_run:
                logger.info(f"[DRY-RUN] Move {file} → {dest}")
            else:
                file.rename(dest)
                logger.info(f"Moved {file.name} → {target_dir.name}/")


def organize_by_date(folder: Path, dry_run=False):
    for file in folder.iterdir():
        if file.is_file():
            ts = file.stat().st_mtime
            date = datetime.fromtimestamp(ts)
            target_dir = folder / date.strftime('%Y-%m')
            target_dir.mkdir(exist_ok=True)
            dest = target_dir / file.name
            dest = ensure_unique_path(dest)
            if dry_run:
                logger.info(f"[DRY-RUN] Move {file} → {dest}")
            else:
                file.rename(dest)
                logger.info(f"Moved to {target_dir.name}/")


def generate_report(folder: Path, fmt='csv', output=None):
    files = []
    for f in folder.rglob('*'):
        if f.is_file():
            stat = f.stat()
            files.append({
                'name': f.name,
                'path': str(f),
                'size_bytes': stat.st_size,
                'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                'type': f.suffix.lower()
            })
    df = pd.DataFrame(files)
    if not output:
        output = folder / f"report.{fmt}"
    if fmt == 'xlsx':
        df.to_excel(output, index=False)
    else:
        df.to_csv(output, index=False)
    logger.info(f"Report saved: {output}")