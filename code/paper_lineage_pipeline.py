#!/usr/bin/env python3
"""MinerU + Exa paper-lineage discovery MVP.

The pipeline intentionally separates factual collection from lineage judgment:
MinerU preserves the paper structure, local parsing collects comparison/citation
evidence, and Exa verifies paper/repository identities.  A human or LLM should
promote only true EXTENDS/USES candidates before repositories are compared.
"""

from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

try:
    import requests  # type: ignore[import-not-found]
except ImportError:  # The rest of the pipeline remains standard-library only.
    requests = None


MINERU_BATCH_CREATE = "https://mineru.net/api/v4/file-urls/batch"
MINERU_BATCH_RESULT = "https://mineru.net/api/v4/extract-results/batch/{batch_id}"
MINERU_URL_CREATE = "https://mineru.net/api/v4/extract/task"
MINERU_URL_RESULT = "https://mineru.net/api/v4/extract/task/{task_id}"
MINERU_AGENT_CREATE = "https://mineru.net/api/v1/agent/parse/file"
MINERU_AGENT_URL_CREATE = "https://mineru.net/api/v1/agent/parse/url"
MINERU_AGENT_RESULT = "https://mineru.net/api/v1/agent/parse/{task_id}"
EXA_SEARCH = "https://api.exa.ai/search"
USER_AGENT = "paper-lineage-mvp/0.1"


class PipelineError(RuntimeError):
    """Expected, user-actionable pipeline failure."""


@dataclass
class Section:
    title: str
    body: str
    level: int


def log(message: str) -> None:
    print(f"[pipeline] {message}", flush=True)


def read_secret(path: Path, label: str) -> str:
    if not path.is_file():
        raise PipelineError(f"Missing {label} file: {path}")
    value = path.read_text(encoding="utf-8-sig").strip()
    if not value:
        raise PipelineError(f"{label} file is empty: {path}")
    return value.splitlines()[0].strip()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def json_dump(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def json_load(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def proxyless_opener() -> urllib.request.OpenerDirector:
    # MinerU signed uploads have previously failed through inherited shell proxies.
    return urllib.request.build_opener(urllib.request.ProxyHandler({}))


def request_bytes(
    method: str,
    url: str,
    *,
    headers: dict[str, str] | None = None,
    data: bytes | None = None,
    timeout: int = 120,
) -> bytes:
    request_headers = {"User-Agent": USER_AGENT, **(headers or {})}
    request = urllib.request.Request(url, data=data, headers=request_headers, method=method)
    try:
        with proxyless_opener().open(request, timeout=timeout) as response:
            return response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1200]
        raise PipelineError(f"HTTP {exc.code} from remote API: {detail}") from exc
    except urllib.error.URLError as exc:
        raise PipelineError(f"Network request failed: {exc.reason}") from exc
    except (http.client.RemoteDisconnected, TimeoutError, ConnectionError, OSError) as exc:
        raise PipelineError(f"Network request failed: {exc}") from exc


def request_json(
    method: str,
    url: str,
    *,
    headers: dict[str, str] | None = None,
    payload: dict[str, Any] | None = None,
    timeout: int = 120,
) -> dict[str, Any]:
    body = None
    request_headers = {"Accept": "application/json", **(headers or {})}
    if payload is not None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        request_headers["Content-Type"] = "application/json"
    raw = request_bytes(
        method,
        url,
        headers=request_headers,
        data=body,
        timeout=timeout,
    )
    try:
        value = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise PipelineError("Remote API returned a non-JSON response") from exc
    if not isinstance(value, dict):
        raise PipelineError("Remote API returned an unexpected JSON shape")
    return value


def upload_file_no_content_type(url: str, file_path: Path, timeout: int = 600) -> None:
    """PUT a signed OSS object without a Content-Type header.

    urllib.request adds application/x-www-form-urlencoded whenever request data
    is present.  MinerU's OSS URL is signed with an empty content type, so that
    implicit header invalidates the signature.
    """
    if requests is not None:
        session = requests.Session()
        session.trust_env = False
        last_error: Exception | None = None
        for attempt in range(1, 5):
            try:
                with file_path.open("rb") as handle:
                    response = session.put(
                        url,
                        data=handle,
                        timeout=(30, timeout),
                    )
                if response.status_code in (200, 201):
                    session.close()
                    return
                raise PipelineError(
                    f"MinerU upload failed with HTTP {response.status_code}: {response.text[:1200]}"
                )
            except requests.RequestException as exc:
                last_error = exc
                if attempt < 4:
                    log(f"MinerU upload connection failed; retrying ({attempt}/4)")
                    time.sleep(2**attempt)
        session.close()
        raise PipelineError(f"MinerU upload failed after retries: {last_error}")

    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise PipelineError("MinerU returned an invalid signed upload URL")
    path = urllib.parse.urlunsplit(("", "", parsed.path, parsed.query, ""))
    connection = http.client.HTTPSConnection(parsed.hostname, parsed.port, timeout=timeout)
    try:
        connection.putrequest("PUT", path)
        connection.putheader("Content-Length", str(file_path.stat().st_size))
        connection.putheader("User-Agent", USER_AGENT)
        connection.endheaders()
        with file_path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                connection.send(chunk)
        response = connection.getresponse()
        detail = response.read(1200).decode("utf-8", errors="replace")
        if response.status not in (200, 201):
            raise PipelineError(f"MinerU upload failed with HTTP {response.status}: {detail}")
    except OSError as exc:
        raise PipelineError(f"MinerU upload failed: {exc}") from exc
    finally:
        connection.close()


def api_data(response: dict[str, Any], service: str) -> dict[str, Any]:
    if response.get("code") != 0:
        raise PipelineError(f"{service} error: {response.get('msg', 'unknown error')}")
    data = response.get("data")
    if not isinstance(data, dict):
        raise PipelineError(f"{service} response is missing data")
    return data


def pdf_page_count(pdf_path: Path) -> int | None:
    executable = shutil.which("pdfinfo") or shutil.which("pdfinfo.exe")
    if not executable:
        return None
    completed = subprocess.run(
        [executable, str(pdf_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if completed.returncode != 0:
        return None
    match = re.search(r"(?m)^Pages:\s*(\d+)\s*$", completed.stdout)
    return int(match.group(1)) if match else None


def safe_extract_zip(zip_path: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    root = destination.resolve()
    with zipfile.ZipFile(zip_path) as archive:
        for member in archive.infolist():
            target = (destination / member.filename).resolve()
            if root != target and root not in target.parents:
                raise PipelineError(f"Unsafe path in MinerU archive: {member.filename}")
        archive.extractall(destination)


def find_mineru_markdown(directory: Path) -> Path:
    matches = sorted(
        directory.rglob("full.md"),
        key=lambda path: (len(path.relative_to(directory).parts), len(str(path))),
    )
    if not matches:
        matches = sorted(directory.rglob("*.md"))
    if not matches:
        raise PipelineError("MinerU archive does not contain a Markdown file")
    return matches[0]


def mineru_convert(
    pdf_path: Path,
    output_dir: Path,
    token: str,
    *,
    poll_seconds: int,
    timeout_seconds: int,
    force: bool,
) -> Path:
    mineru_dir = output_dir / "mineru"
    state_path = output_dir / "mineru_state.json"
    pdf_hash = sha256_file(pdf_path)
    state = json_load(state_path)

    if not force and state.get("pdf_sha256") == pdf_hash:
        existing = state.get("markdown_path")
        if existing and Path(existing).is_file():
            log(f"Reusing MinerU Markdown: {existing}")
            return Path(existing)

    headers = {"Authorization": f"Bearer {token}"}
    batch_id = state.get("batch_id") if state.get("pdf_sha256") == pdf_hash else None
    needs_new_batch = not batch_id or force or (
        state.get("stage") == "uploading" and not state.get("upload_url")
    )
    if needs_new_batch:
        log("Requesting a MinerU upload URL")
        response = request_json(
            "POST",
            MINERU_BATCH_CREATE,
            headers=headers,
            payload={
                "files": [
                    {
                        "name": pdf_path.name,
                        "data_id": f"paper_{pdf_hash[:16]}",
                        "is_ocr": False,
                    }
                ],
                "model_version": "vlm",
                "language": "en",
                "enable_formula": True,
                "enable_table": True,
            },
        )
        data = api_data(response, "MinerU")
        batch_id = data.get("batch_id")
        upload_urls = data.get("file_urls")
        if not batch_id or not isinstance(upload_urls, list) or len(upload_urls) != 1:
            raise PipelineError("MinerU did not return one batch id and upload URL")
        state = {
            "pdf": str(pdf_path.resolve()),
            "pdf_sha256": pdf_hash,
            "batch_id": batch_id,
            "stage": "uploading",
            "upload_url": upload_urls[0],
        }
        json_dump(state_path, state)
    if state.get("stage") == "uploading":
        upload_url = state.get("upload_url")
        if not upload_url:
            raise PipelineError("MinerU upload state is missing its signed URL; rerun with --force-mineru")
        log("Uploading the PDF to MinerU")
        upload_file_no_content_type(upload_url, pdf_path, timeout=max(300, timeout_seconds))
        state["stage"] = "uploaded"
        state.pop("upload_url", None)
        json_dump(state_path, state)
    else:
        log(f"Resuming MinerU batch {batch_id}")

    deadline = time.monotonic() + timeout_seconds
    last_status = None
    result: dict[str, Any] | None = None
    while time.monotonic() < deadline:
        response = request_json(
            "GET",
            MINERU_BATCH_RESULT.format(batch_id=batch_id),
            headers=headers,
        )
        data = api_data(response, "MinerU")
        items = data.get("extract_result")
        if not isinstance(items, list) or not items:
            raise PipelineError("MinerU result contains no extraction item")
        result = items[0]
        status = result.get("state", "unknown")
        if status != last_status:
            progress = result.get("extract_progress") or {}
            suffix = ""
            if progress.get("total_pages"):
                suffix = f" ({progress.get('extracted_pages', 0)}/{progress['total_pages']} pages)"
            log(f"MinerU status: {status}{suffix}")
            last_status = status
        if status == "done":
            break
        if status == "failed":
            raise PipelineError(f"MinerU extraction failed: {result.get('err_msg', 'unknown error')}")
        time.sleep(poll_seconds)
    else:
        raise PipelineError(
            f"MinerU polling timed out; rerun to resume batch {batch_id}"
        )

    assert result is not None
    archive_url = result.get("full_zip_url")
    if not archive_url:
        raise PipelineError("MinerU completed without a result archive URL")
    output_dir.mkdir(parents=True, exist_ok=True)
    archive_path = output_dir / "mineru_result.zip"
    log("Downloading and unpacking the MinerU result")
    archive_path.write_bytes(request_bytes("GET", archive_url, timeout=300))
    if mineru_dir.exists():
        shutil.rmtree(mineru_dir)
    safe_extract_zip(archive_path, mineru_dir)
    markdown_path = find_mineru_markdown(mineru_dir).resolve()
    state.update({"stage": "done", "markdown_path": str(markdown_path)})
    json_dump(state_path, state)
    log(f"MinerU Markdown ready: {markdown_path}")
    return markdown_path


def mineru_url_convert(
    pdf_path: Path,
    source_url: str,
    output_dir: Path,
    token: str,
    *,
    poll_seconds: int,
    timeout_seconds: int,
    force: bool,
) -> Path:
    """Precision MinerU conversion where MinerU fetches a public PDF URL."""
    mineru_dir = output_dir / "mineru"
    state_path = output_dir / "mineru_url_state.json"
    pdf_hash = sha256_file(pdf_path)
    state = json_load(state_path)
    identity_matches = (
        state.get("pdf_sha256") == pdf_hash and state.get("source_url") == source_url
    )
    if not force and identity_matches:
        existing = state.get("markdown_path")
        if existing and Path(existing).is_file():
            log(f"Reusing MinerU Markdown: {existing}")
            return Path(existing)

    headers = {"Authorization": f"Bearer {token}"}
    task_id = state.get("task_id") if identity_matches and not force else None
    if not task_id:
        log("Submitting the public PDF URL to MinerU Precision")
        response = request_json(
            "POST",
            MINERU_URL_CREATE,
            headers=headers,
            payload={
                "url": source_url,
                "model_version": "vlm",
                "language": "en",
                "enable_formula": True,
                "enable_table": True,
                "is_ocr": False,
                "data_id": f"paper_{pdf_hash[:16]}",
            },
        )
        data = api_data(response, "MinerU")
        task_id = data.get("task_id")
        if not task_id:
            raise PipelineError("MinerU did not return a task id")
        state = {
            "pdf": str(pdf_path.resolve()),
            "pdf_sha256": pdf_hash,
            "source_url": source_url,
            "task_id": task_id,
            "stage": "submitted",
        }
        json_dump(state_path, state)
    else:
        log(f"Resuming MinerU task {task_id}")

    deadline = time.monotonic() + timeout_seconds
    last_status = None
    result: dict[str, Any] = {}
    while time.monotonic() < deadline:
        response = request_json(
            "GET", MINERU_URL_RESULT.format(task_id=task_id), headers=headers
        )
        result = api_data(response, "MinerU")
        status = result.get("state", "unknown")
        if status != last_status:
            progress = result.get("extract_progress") or {}
            suffix = ""
            if progress.get("total_pages"):
                suffix = f" ({progress.get('extracted_pages', 0)}/{progress['total_pages']} pages)"
            log(f"MinerU status: {status}{suffix}")
            last_status = status
        if status == "done":
            break
        if status == "failed":
            raise PipelineError(f"MinerU extraction failed: {result.get('err_msg', 'unknown error')}")
        time.sleep(poll_seconds)
    else:
        raise PipelineError(f"MinerU polling timed out; rerun to resume task {task_id}")

    archive_url = result.get("full_zip_url")
    if not archive_url:
        raise PipelineError("MinerU completed without a result archive URL")
    archive_path = output_dir / "mineru_result.zip"
    log("Downloading and unpacking the MinerU result")
    archive_path.write_bytes(request_bytes("GET", archive_url, timeout=300))
    if mineru_dir.exists():
        shutil.rmtree(mineru_dir)
    safe_extract_zip(archive_path, mineru_dir)
    markdown_path = find_mineru_markdown(mineru_dir).resolve()
    state.update({"stage": "done", "markdown_path": str(markdown_path)})
    json_dump(state_path, state)
    log(f"MinerU Markdown ready: {markdown_path}")
    return markdown_path


def mineru_agent_convert(
    pdf_path: Path,
    output_dir: Path,
    *,
    poll_seconds: int,
    timeout_seconds: int,
    force: bool,
    source_url: str | None,
) -> Path:
    """Use MinerU's <=20-page Agent endpoint as a lightweight fallback."""
    result_dir = output_dir / "mineru_agent"
    markdown_path = (result_dir / "full.md").resolve()
    state_path = output_dir / "mineru_agent_state.json"
    pdf_hash = sha256_file(pdf_path)
    state = json_load(state_path)
    state_identity_matches = (
        state.get("pdf_sha256") == pdf_hash and state.get("source_url") == source_url
    )
    if not force and state_identity_matches and markdown_path.is_file():
        log(f"Reusing MinerU Agent Markdown: {markdown_path}")
        return markdown_path

    task_id = state.get("task_id") if state_identity_matches else None
    needs_new_task = not task_id or force or (
        state.get("stage") == "uploading" and not state.get("upload_url")
    )
    if needs_new_task:
        log("Requesting a MinerU Agent upload URL")
        payload = {
            "file_name": pdf_path.name,
            "language": "en",
            "enable_table": True,
            "is_ocr": False,
            "enable_formula": True,
        }
        endpoint = MINERU_AGENT_CREATE
        if source_url:
            payload["url"] = source_url
            endpoint = MINERU_AGENT_URL_CREATE
        response = request_json("POST", endpoint, payload=payload)
        data = api_data(response, "MinerU Agent")
        task_id = data.get("task_id")
        upload_url = data.get("file_url")
        if not task_id or (not source_url and not upload_url):
            raise PipelineError("MinerU Agent did not return the expected task information")
        state = {
            "pdf": str(pdf_path.resolve()),
            "pdf_sha256": pdf_hash,
            "source_url": source_url,
            "task_id": task_id,
            "stage": "submitted" if source_url else "uploading",
        }
        if upload_url:
            state["upload_url"] = upload_url
        json_dump(state_path, state)
    if state.get("stage") == "uploading":
        upload_url = state.get("upload_url")
        if not upload_url:
            raise PipelineError("MinerU Agent upload URL is missing; rerun with --force-mineru")
        log("Uploading the PDF to MinerU Agent")
        upload_file_no_content_type(upload_url, pdf_path, timeout=max(300, timeout_seconds))
        state["stage"] = "uploaded"
        state.pop("upload_url", None)
        json_dump(state_path, state)
    else:
        log(f"Resuming MinerU Agent task {task_id}")

    deadline = time.monotonic() + timeout_seconds
    last_status = None
    result: dict[str, Any] = {}
    while time.monotonic() < deadline:
        response = request_json("GET", MINERU_AGENT_RESULT.format(task_id=task_id))
        result = api_data(response, "MinerU Agent")
        status = result.get("state", "unknown")
        if status != last_status:
            log(f"MinerU Agent status: {status}")
            last_status = status
        if status == "done":
            break
        if status == "failed":
            raise PipelineError(
                f"MinerU Agent extraction failed: {result.get('err_msg', 'unknown error')}"
            )
        time.sleep(poll_seconds)
    else:
        raise PipelineError(f"MinerU Agent polling timed out; rerun to resume task {task_id}")

    markdown_url = result.get("markdown_url")
    if not markdown_url:
        raise PipelineError("MinerU Agent completed without a Markdown URL")
    result_dir.mkdir(parents=True, exist_ok=True)
    markdown_path.write_bytes(request_bytes("GET", markdown_url, timeout=300))
    state.update({"stage": "done", "markdown_path": str(markdown_path)})
    json_dump(state_path, state)
    log(f"MinerU Agent Markdown ready: {markdown_path}")
    return markdown_path


def parse_sections(markdown: str) -> list[Section]:
    matches = list(re.finditer(r"(?m)^(#{1,6})\s+(.+?)\s*$", markdown))
    sections: list[Section] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown)
        sections.append(
            Section(
                title=re.sub(r"[*_`]", "", match.group(2)).strip(),
                body=markdown[match.end() : end].strip(),
                level=len(match.group(1)),
            )
        )
    return sections


def paper_title(markdown: str, sections: list[Section]) -> str:
    if sections:
        first = sections[0].title.strip()
        if first and not re.search(r"abstract|introduction", first, re.I):
            return first
    for line in markdown.splitlines():
        clean = re.sub(r"[*_#]", "", line).strip()
        if len(clean) >= 20:
            return clean[:300]
    return "Unknown paper"


def unique(values: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    output: list[str] = []
    for value in values:
        normalized = value.rstrip(".,);]")
        key = normalized.casefold()
        if normalized and key not in seen:
            seen.add(key)
            output.append(normalized)
    return output


def github_urls(markdown: str) -> list[str]:
    return unique(
        re.findall(
            r"https?://(?:www\.)?github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",
            markdown,
            flags=re.I,
        )
    )


def reference_entries(sections: list[Section]) -> list[str]:
    refs = next((section.body for section in sections if re.search(r"references|bibliography", section.title, re.I)), "")
    if not refs:
        return []
    # MinerU normally separates bibliography entries with blank lines.  Join
    # wrapped lines inside each entry but preserve each paragraph as one record.
    paragraphs = [re.sub(r"\s+", " ", part).strip() for part in re.split(r"\n\s*\n", refs)]
    return [part for part in paragraphs if len(part) >= 20]


def citation_keys(text: str) -> list[tuple[str, str]]:
    keys: list[tuple[str, str]] = []
    groups = re.findall(
        r"[\[(]([^\]\)\n]{0,140}?\b(?:19\d{2}|20\d{2}))\s*[\])]",
        text,
    )
    for group in groups:
        for citation in group.split(";"):
            year_match = re.search(r"(19\d{2}|20\d{2})\s*$", citation)
            surname_match = re.match(r"\s*([A-Z][A-Za-z'’-]+)", citation)
            if year_match and surname_match:
                keys.append((surname_match.group(1).casefold(), year_match.group(1)))
    return list(dict.fromkeys(keys))


def find_reference(key: tuple[str, str], references: list[str]) -> str | None:
    surname, year = key
    for entry in references:
        if surname in entry.casefold() and year in entry:
            return entry
    return None


def method_labels(text: str) -> list[str]:
    labels = re.findall(
        r"(?m)^(?:\*\*)?([A-Za-z][A-Za-z0-9+_/-]*(?:\s+[A-Za-z][A-Za-z0-9+_/-]*){0,3})(?:\*\*)?\.\s+",
        text,
    )
    blocked = {"we", "the", "this", "following", "evaluation", "additional details"}
    return unique(label for label in labels if label.casefold() not in blocked)


def evidence_excerpt(text: str, needle: str, width: int = 360) -> str:
    compact = re.sub(r"\s+", " ", text)
    index = compact.casefold().find(needle.casefold())
    if index < 0:
        return compact[:width]
    start = max(0, index - width // 3)
    return compact[start : start + width].strip()


def collect_candidates(markdown: str, sections: list[Section]) -> list[dict[str, Any]]:
    references = reference_entries(sections)
    relevant = [
        section
        for section in sections
        if re.search(r"compared methods|comparison|baselines?|related work", section.title, re.I)
    ]
    relevant.sort(
        key=lambda section: 0
        if re.search(r"compared methods|comparison|baselines?", section.title, re.I)
        else 1
    )
    candidates: list[dict[str, Any]] = []
    seen: set[str] = set()
    for section in relevant:
        relation = "COMPARES_WITH" if re.search(r"compared|comparison|baseline", section.title, re.I) else "RELATED"
        paragraphs = [part.strip() for part in re.split(r"\n\s*\n", section.body) if part.strip()]
        for paragraph in paragraphs:
            labels = method_labels(paragraph)
            method = labels[0] if labels else None
            keys = citation_keys(paragraph)
            if method and not keys and method.casefold() == "gcn":
                keys = [("kipf", "2017")]
            for key in keys:
                entry = find_reference(key, references)
                identity = entry or f"{key[0]} {key[1]}"
                dedupe_key = identity.casefold()
                if dedupe_key in seen:
                    continue
                seen.add(dedupe_key)
                candidates.append(
                    {
                        "method": method,
                        "citation_key": f"{key[0]} {key[1]}",
                        "reference": entry,
                        "source_section": section.title,
                        "initial_relation": relation,
                        "evidence": re.sub(r"\s+", " ", paragraph)[:600],
                    }
                )
            if method and not keys:
                dedupe_key = f"method:{method.casefold()}"
                if dedupe_key not in seen:
                    seen.add(dedupe_key)
                    candidates.append(
                        {
                            "method": method,
                            "citation_key": None,
                            "reference": None,
                            "source_section": section.title,
                            "initial_relation": relation,
                            "evidence": re.sub(r"\s+", " ", paragraph)[:600],
                        }
                    )
    return candidates


def clean_exa_results(response: dict[str, Any]) -> list[dict[str, Any]]:
    cleaned: list[dict[str, Any]] = []
    for item in response.get("results") or []:
        if not isinstance(item, dict):
            continue
        cleaned.append(
            {
                key: item.get(key)
                for key in ("title", "url", "id", "author", "publishedDate")
                if item.get(key) is not None
            }
        )
    return cleaned


def exa_search(
    key: str,
    query: str,
    *,
    domains: list[str] | None = None,
    category: str | None = None,
    num_results: int = 5,
    cache_dir: Path | None = None,
) -> list[dict[str, Any]]:
    payload: dict[str, Any] = {
        "query": query[:1200],
        "type": "auto",
        "numResults": num_results,
    }
    if domains:
        payload["includeDomains"] = domains
    if category:
        payload["category"] = category
    cache_path = None
    if cache_dir is not None:
        cache_key = hashlib.sha256(
            json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
        ).hexdigest()
        cache_path = cache_dir / f"{cache_key}.json"
        if cache_path.is_file():
            return json.loads(cache_path.read_text(encoding="utf-8"))
    last_error: PipelineError | None = None
    for attempt in range(1, 5):
        try:
            response = request_json(
                "POST",
                EXA_SEARCH,
                headers={"x-api-key": key},
                payload=payload,
            )
            results = clean_exa_results(response)
            if cache_path is not None:
                json_dump(cache_path, results)
            return results
        except PipelineError as exc:
            last_error = exc
            message = str(exc)
            if re.search(r"HTTP (?:400|401|403|404)", message) or attempt == 4:
                raise
            log(f"Exa request failed; retrying ({attempt}/4)")
            time.sleep(2**attempt)
    assert last_error is not None
    raise last_error


def candidate_query(candidate: dict[str, Any]) -> str:
    reference = candidate.get("reference")
    if reference:
        return re.sub(r"\s+", " ", reference)[:900]
    method = candidate.get("method") or candidate.get("citation_key")
    return f'"{method}" research paper'


def render_report(discovery: dict[str, Any]) -> str:
    lines = [
        f"# {discovery['paper']['title']} - 论文谱系候选报告",
        "",
        "> 这份报告区分“事实收集”和“谱系判断”。出现在对比实验里的论文默认是 `COMPARES_WITH`；只有在阅读上下文后确认目标方法直接继承或使用它，才能提升为 `EXTENDS` / `USES`。",
        "",
        "## 目标论文",
        "",
        f"- PDF：`{discovery['paper']['pdf']}`",
        f"- MinerU Markdown：`{discovery['paper']['markdown']}`",
    ]
    for url in discovery["paper"].get("github_urls") or []:
        lines.append(f"- 论文内 GitHub：{url}")
    for item in discovery["paper"].get("exa_github") or []:
        lines.append(f"- Exa GitHub 候选：[{item.get('title') or item.get('url')}]({item.get('url')})")

    lines.extend(["", "## 前置/对比候选", ""])
    for index, candidate in enumerate(discovery.get("candidates") or [], start=1):
        label = candidate.get("method") or candidate.get("citation_key") or f"candidate-{index}"
        lines.extend(
            [
                f"### {index}. {label}",
                "",
                f"- 初始关系：`{candidate.get('initial_relation')}`",
                f"- 来源小节：{candidate.get('source_section')}",
            ]
        )
        if candidate.get("reference"):
            lines.append(f"- 参考文献记录：{candidate['reference']}")
        lines.append(f"- 论文上下文：{candidate.get('evidence')}")
        for item in candidate.get("exa_papers") or []:
            lines.append(f"- Exa 论文：[{item.get('title') or item.get('url')}]({item.get('url')})")
        for item in candidate.get("exa_github") or []:
            lines.append(f"- Exa GitHub：[{item.get('title') or item.get('url')}]({item.get('url')})")
        lines.append("")

    lines.extend(
        [
            "## 下一步选择规则",
            "",
            "1. 保留论文方法部分明确写有 `extend`、`build on`、`use`、`based on` 的候选。",
            "2. 纯粹作为实验分数参照的候选保留为 `COMPARES_WITH`，不进入递归谱系。",
            "3. 对选中的 3-4 篇论文再锁定发表时间附近的仓库 commit，生成 repo map 后交给大模型做代码级增量分析。",
            "",
        ]
    )
    return "\n".join(lines)


def discover(
    pdf_path: Path,
    markdown_path: Path,
    output_dir: Path,
    exa_key: str,
    *,
    max_candidates: int,
) -> dict[str, Any]:
    markdown = markdown_path.read_text(encoding="utf-8", errors="replace")
    sections = parse_sections(markdown)
    title = paper_title(markdown, sections)
    direct_github = github_urls(markdown)
    log(f"Parsed paper title: {title}")

    log("Using Exa to verify the target paper repository")
    cache_dir = output_dir / "exa_cache"
    target_repos = exa_search(
        exa_key,
        f'"{title}" GitHub source code',
        domains=["github.com"],
        num_results=5,
        cache_dir=cache_dir,
    )
    candidates = collect_candidates(markdown, sections)[:max_candidates]
    log(f"Collected {len(candidates)} citation/method candidates")
    for index, candidate in enumerate(candidates, start=1):
        query = candidate_query(candidate)
        label = candidate.get("method") or candidate.get("citation_key") or str(index)
        log(f"Exa verification {index}/{len(candidates)}: {label}")
        candidate["exa_papers"] = exa_search(
            exa_key,
            query,
            category="research paper",
            num_results=3,
            cache_dir=cache_dir,
        )
        repo_query = f"{query} GitHub source code"
        candidate["exa_github"] = exa_search(
            exa_key,
            repo_query,
            domains=["github.com"],
            num_results=4,
            cache_dir=cache_dir,
        )
        json_dump(
            output_dir / "discovery_partial.json",
            {
                "paper": {"title": title, "github_urls": direct_github, "exa_github": target_repos},
                "candidates": candidates[:index],
            },
        )

    discovery = {
        "paper": {
            "title": title,
            "pdf": str(pdf_path.resolve()),
            "pages": pdf_page_count(pdf_path),
            "markdown": str(markdown_path.resolve()),
            "github_urls": direct_github,
            "exa_github": target_repos,
        },
        "candidates": candidates,
    }
    json_dump(output_dir / "discovery.json", discovery)
    (output_dir / "lineage_candidates.md").write_text(
        render_report(discovery), encoding="utf-8"
    )
    return discovery


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert one paper with MinerU and verify lineage/repository candidates with Exa."
    )
    parser.add_argument("pdf", type=Path, help="Local PDF path")
    parser.add_argument("--output", type=Path, default=None, help="Output directory")
    parser.add_argument("--mineru-token-file", type=Path, default=Path("转mdapikey.md"))
    parser.add_argument("--exa-key-file", type=Path, default=Path("exaapi.md"))
    parser.add_argument("--markdown", type=Path, help="Reuse an existing Markdown file and skip MinerU")
    parser.add_argument(
        "--source-url",
        help="Optional public URL for the same PDF; avoids signed local upload in Agent mode",
    )
    parser.add_argument(
        "--mineru-mode",
        choices=("precision", "agent"),
        default="precision",
        help="Precision API (<=200 pages) or Agent fallback (<=20 pages)",
    )
    parser.add_argument("--force-mineru", action="store_true", help="Create a fresh MinerU batch")
    parser.add_argument("--poll-seconds", type=int, default=8)
    parser.add_argument("--timeout-seconds", type=int, default=1800)
    parser.add_argument("--max-candidates", type=int, default=8)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    pdf_path = args.pdf.resolve()
    if not pdf_path.is_file():
        raise PipelineError(f"PDF does not exist: {pdf_path}")
    pages = pdf_page_count(pdf_path)
    if pages is not None:
        log(f"PDF pages: {pages}")
        if pages > 200 and not args.markdown:
            raise PipelineError(
                "This MVP accepts up to 200 pages per MinerU batch. Split the PDF first, then rerun."
            )
    output_dir = (args.output or Path("outputs") / pdf_path.stem).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    exa_key = read_secret(args.exa_key_file.resolve(), "Exa API key")
    if args.markdown:
        markdown_path = args.markdown.resolve()
        if not markdown_path.is_file():
            raise PipelineError(f"Markdown does not exist: {markdown_path}")
    else:
        if args.mineru_mode == "agent":
            if pages is not None and pages > 20:
                raise PipelineError("MinerU Agent mode accepts at most 20 pages")
            markdown_path = mineru_agent_convert(
                pdf_path,
                output_dir,
                poll_seconds=max(2, args.poll_seconds),
                timeout_seconds=max(60, args.timeout_seconds),
                force=args.force_mineru,
                source_url=args.source_url,
            )
        else:
            mineru_token = read_secret(args.mineru_token_file.resolve(), "MinerU token")
            if args.source_url:
                markdown_path = mineru_url_convert(
                    pdf_path,
                    args.source_url,
                    output_dir,
                    mineru_token,
                    poll_seconds=max(2, args.poll_seconds),
                    timeout_seconds=max(60, args.timeout_seconds),
                    force=args.force_mineru,
                )
            else:
                markdown_path = mineru_convert(
                    pdf_path,
                    output_dir,
                    mineru_token,
                    poll_seconds=max(2, args.poll_seconds),
                    timeout_seconds=max(60, args.timeout_seconds),
                    force=args.force_mineru,
                )

    discover(
        pdf_path,
        markdown_path,
        output_dir,
        exa_key,
        max_candidates=max(1, args.max_candidates),
    )
    log(f"Candidate report: {output_dir / 'lineage_candidates.md'}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except PipelineError as exc:
        print(f"[pipeline] ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
