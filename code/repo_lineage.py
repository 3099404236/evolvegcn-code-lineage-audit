#!/usr/bin/env python3
"""Clone selected paper repositories, lock historical commits, and build repo maps."""

from __future__ import annotations

import argparse
import ast
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


CODE_SUFFIXES = {
    ".py",
    ".pyx",
    ".c",
    ".cc",
    ".cpp",
    ".h",
    ".hpp",
    ".cu",
    ".java",
    ".m",
    ".js",
    ".ts",
    ".sh",
    ".yaml",
    ".yml",
    ".json",
    ".toml",
    ".ini",
    ".cfg",
}
SKIP_DIRS = {
    ".git",
    ".github",
    "node_modules",
    "vendor",
    "third_party",
    "data",
    "datasets",
    "results",
    "output",
    "outputs",
    "logs",
    "__pycache__",
}


class RepoError(RuntimeError):
    pass


@dataclass
class CommandResult:
    stdout: str
    stderr: str


def log(message: str) -> None:
    print(f"[repos] {message}", flush=True)


def run(command: list[str], *, cwd: Path | None = None) -> CommandResult:
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    completed = subprocess.run(
        command,
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout).strip()[-2000:]
        raise RepoError(f"Command failed ({' '.join(command[:3])}): {detail}")
    return CommandResult(completed.stdout.strip(), completed.stderr.strip())


def dump_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def lock_repository(spec: dict[str, Any], repos_dir: Path, *, refresh: bool) -> dict[str, Any]:
    name = spec["name"]
    repo_dir = repos_dir / name
    if not (repo_dir / ".git").is_dir():
        log(f"Cloning {name}: {spec['url']}")
        repos_dir.mkdir(parents=True, exist_ok=True)
        run(["git", "-c", "core.longpaths=true", "clone", spec["url"], str(repo_dir)])
    elif refresh:
        log(f"Refreshing remote refs for {name}")
        run(["git", "fetch", "--all", "--tags", "--prune"], cwd=repo_dir)
    else:
        log(f"Reusing local clone: {name}")

    requested_commit = spec.get("commit")
    cutoff = spec.get("cutoff")
    fallback = None
    if requested_commit:
        commit = run(["git", "rev-parse", requested_commit], cwd=repo_dir).stdout
    elif cutoff:
        commit = run(
            ["git", "log", "--all", "-1", f"--before={cutoff}", "--format=%H"],
            cwd=repo_dir,
        ).stdout
        if not commit:
            commit = run(["git", "rev-list", "--all", "--reverse"], cwd=repo_dir).stdout.splitlines()[0]
            fallback = "No commit existed before cutoff; used the repository's first commit."
    else:
        commit = run(["git", "rev-parse", "HEAD"], cwd=repo_dir).stdout
    run(["git", "checkout", "--detach", commit], cwd=repo_dir)
    full_commit = run(["git", "rev-parse", "HEAD"], cwd=repo_dir).stdout
    commit_date = run(["git", "show", "-s", "--format=%cI", "HEAD"], cwd=repo_dir).stdout
    subject = run(["git", "show", "-s", "--format=%s", "HEAD"], cwd=repo_dir).stdout
    return {
        **spec,
        "path": str(repo_dir.resolve()),
        "locked_commit": full_commit,
        "commit_date": commit_date,
        "commit_subject": subject,
        "fallback": fallback,
    }


def iter_code_files(repo_dir: Path) -> Iterable[Path]:
    for path in sorted(repo_dir.rglob("*")):
        if not path.is_file() or path.suffix.casefold() not in CODE_SUFFIXES:
            continue
        if any(part.casefold() in SKIP_DIRS for part in path.relative_to(repo_dir).parts[:-1]):
            continue
        if path.stat().st_size > 500_000:
            continue
        yield path


def format_args(node: ast.arguments) -> str:
    try:
        return ast.unparse(node)
    except Exception:
        names = [argument.arg for argument in node.posonlyargs + node.args]
        if node.vararg:
            names.append(f"*{node.vararg.arg}")
        names.extend(argument.arg for argument in node.kwonlyargs)
        if node.kwarg:
            names.append(f"**{node.kwarg.arg}")
        return ", ".join(names)


def python_symbols(path: Path) -> tuple[list[str], list[str], str | None]:
    source = path.read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return [], [], f"SyntaxError at line {exc.lineno}: {exc.msg}"
    symbols: list[str] = []
    imports: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            bases = ", ".join(ast.unparse(base) for base in node.bases)
            symbols.append(f"L{node.lineno} class {node.name}({bases})")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            prefix = "async " if isinstance(node, ast.AsyncFunctionDef) else ""
            symbols.append(f"L{node.lineno} {prefix}def {node.name}({format_args(node.args)})")
        elif isinstance(node, ast.Import):
            imports.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            imports.append(module)
    return sorted(symbols, key=lambda value: int(value.split("L", 1)[1].split(" ", 1)[0])), sorted(set(imports)), None


def build_repo_map(record: dict[str, Any], maps_dir: Path) -> dict[str, Any]:
    repo_dir = Path(record["path"])
    files = list(iter_code_files(repo_dir))
    suffix_counts: dict[str, int] = {}
    python_details: list[dict[str, Any]] = []
    for path in files:
        suffix = path.suffix.casefold()
        suffix_counts[suffix] = suffix_counts.get(suffix, 0) + 1
        if suffix == ".py":
            symbols, imports, error = python_symbols(path)
            python_details.append(
                {
                    "path": path.relative_to(repo_dir).as_posix(),
                    "symbols": symbols,
                    "imports": imports,
                    "parse_error": error,
                    "bytes": path.stat().st_size,
                }
            )
    map_data = {
        "name": record["name"],
        "role": record.get("role"),
        "paper": record.get("paper"),
        "repository": record["url"],
        "locked_commit": record["locked_commit"],
        "commit_date": record["commit_date"],
        "cutoff": record.get("cutoff"),
        "file_count": len(files),
        "suffix_counts": dict(sorted(suffix_counts.items())),
        "files": [path.relative_to(repo_dir).as_posix() for path in files],
        "python": python_details,
    }
    dump_json(maps_dir / f"{record['name']}.json", map_data)

    lines = [
        f"# {record['name']} repo map",
        "",
        f"- Role: {record.get('role')}",
        f"- Paper: {record.get('paper')}",
        f"- Repository: {record['url']}",
        f"- Locked commit: `{record['locked_commit']}`",
        f"- Commit date: {record['commit_date']}",
        f"- Requested cutoff: {record.get('cutoff')}",
        f"- Code/config files: {len(files)}",
        "",
        "## File tree",
        "",
        "```text",
        *map_data["files"],
        "```",
        "",
        "## Python symbols",
        "",
    ]
    for detail in python_details:
        lines.append(f"### {detail['path']}")
        lines.append("")
        if detail["parse_error"]:
            lines.append(f"- Parse error: {detail['parse_error']}")
        if detail["imports"]:
            lines.append(f"- Imports: {', '.join(detail['imports'])}")
        if detail["symbols"]:
            lines.extend(["", "```text", *detail["symbols"], "```"])
        lines.append("")
    (maps_dir / f"{record['name']}.md").write_text("\n".join(lines), encoding="utf-8")
    return map_data


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("selection", type=Path)
    parser.add_argument("--refresh", action="store_true")
    args = parser.parse_args()
    selection_path = args.selection.resolve()
    data = json.loads(selection_path.read_text(encoding="utf-8"))
    output_dir = selection_path.parent
    repos_dir = output_dir / "repos"
    maps_dir = output_dir / "repo_maps"
    records: list[dict[str, Any]] = []
    maps: list[dict[str, Any]] = []
    for spec in data["repositories"]:
        record = lock_repository(spec, repos_dir, refresh=args.refresh)
        records.append(record)
        log(f"Building repo map: {record['name']}")
        maps.append(build_repo_map(record, maps_dir))
    dump_json(output_dir / "repos_manifest.json", {"repositories": records})
    log(f"Repository manifest: {output_dir / 'repos_manifest.json'}")
    log(f"Repo maps: {maps_dir}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RepoError as exc:
        print(f"[repos] ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
