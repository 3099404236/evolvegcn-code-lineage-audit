#!/usr/bin/env python3
"""Download the selected papers and normalize them through MinerU Precision."""

from __future__ import annotations

import argparse
import json
import shutil
import time
from pathlib import Path
from typing import Any

import requests

import paper_lineage_pipeline as pipeline


class CorpusError(RuntimeError):
    pass


def log(message: str) -> None:
    print(f"[corpus] {message}", flush=True)


def download(url: str, destination: Path) -> None:
    if destination.is_file() and destination.stat().st_size > 10_000:
        log(f"Reusing PDF: {destination}")
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    last_error: Exception | None = None
    for trust_env in (False, True):
        session.trust_env = trust_env
        for attempt in range(1, 4):
            try:
                response = session.get(url, timeout=(30, 180))
                response.raise_for_status()
                content_type = response.headers.get("content-type", "")
                if len(response.content) < 10_000 or not response.content.startswith(b"%PDF"):
                    raise CorpusError(
                        f"Download is not a valid PDF ({content_type}, {len(response.content)} bytes)"
                    )
                destination.write_bytes(response.content)
                session.close()
                log(f"Downloaded PDF: {destination} ({len(response.content)} bytes)")
                return
            except (requests.RequestException, CorpusError) as exc:
                last_error = exc
                if attempt < 3:
                    time.sleep(2**attempt)
    session.close()
    raise CorpusError(f"Could not download {url}: {last_error}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path, nargs="?", default=Path("paper_corpus.json"))
    parser.add_argument("--output", type=Path, default=Path("outputs/paper_paragraph_analysis"))
    parser.add_argument("--force-mineru", action="store_true")
    args = parser.parse_args()

    root = Path.cwd().resolve()
    manifest_path = args.manifest.resolve()
    output_dir = args.output.resolve()
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    token = pipeline.read_secret((root / "转mdapikey.md").resolve(), "MinerU token")
    ready: list[dict[str, Any]] = []

    for item in data["papers"]:
        slug = item["slug"]
        log(f"Preparing {slug}: {item['title']}")
        if item.get("local_pdf"):
            pdf_path = (root / item["local_pdf"]).resolve()
            if not pdf_path.is_file():
                raise CorpusError(f"Local PDF is missing: {pdf_path}")
        else:
            pdf_path = output_dir / "pdfs" / f"{item['arxiv_id']}.pdf"
            download(item["url"], pdf_path)

        existing_markdown = item.get("existing_markdown")
        if existing_markdown:
            markdown_path = (root / existing_markdown).resolve()
            if not markdown_path.is_file():
                raise CorpusError(f"Existing Markdown is missing: {markdown_path}")
        else:
            paper_output = output_dir / "papers" / slug
            markdown_path = pipeline.mineru_url_convert(
                pdf_path,
                item["url"],
                paper_output,
                token,
                poll_seconds=8,
                timeout_seconds=1800,
                force=args.force_mineru,
            )

        ready.append(
            {
                **item,
                "pdf": str(pdf_path.resolve()),
                "pages": pipeline.pdf_page_count(pdf_path),
                "markdown": str(markdown_path.resolve()),
            }
        )
    pipeline.json_dump(output_dir / "corpus_ready.json", {"papers": ready})
    log(f"Corpus manifest: {output_dir / 'corpus_ready.json'}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CorpusError, pipeline.PipelineError) as exc:
        print(f"[corpus] ERROR: {exc}")
        raise SystemExit(2)
