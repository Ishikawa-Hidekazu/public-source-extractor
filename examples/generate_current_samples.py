"""Regenerate the 0.1.3 documentation samples offline with a mocked provider."""

from contextlib import redirect_stdout
from datetime import datetime, timezone
import io
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def generate(mode):
    from public_source_extractor import cli
    from public_source_extractor.provider import ProviderResult

    content = {"title": "Synthetic 0.1.3 sample", "summary": "Mocked response; not a live fetch.",
               "main_argument": "Extraction is not verification.",
               "key_points": ["Check important claims at the original publisher."],
               "external_sources": []}
    if mode == "markdown":
        content = "# Synthetic 0.1.3 sample\n\nMocked response; not a live fetch. Check the original publisher."
    result = ProviderResult(content=content, resolved_url="https://example.com/",
        title="Synthetic 0.1.3 sample", description="Offline documentation fixture",
        content_type="text/html", source_http_status=200, provider_http_status=200,
        credits_used=0, elapsed_ms=0)
    out = io.StringIO()
    with patch.object(cli.FirecrawlKeylessProvider, "extract", return_value=result) as mock, \
         patch("public_source_extractor.output.datetime") as clock, redirect_stdout(out):
        clock.now.return_value = datetime(2026, 12, 16, tzinfo=timezone.utc)
        code = cli.run(["https://example.com/", "--mode", mode, "--pretty"])
    assert code == 0 and mock.call_count == 1
    return out.getvalue()


if __name__ == "__main__":
    for mode, suffix in (("json", "json"), ("markdown", "md")):
        rendered = generate(mode)
        if mode == "json":
            assert "content_unverified" in [w["code"] for w in json.loads(rendered)["warnings"]]
        else:
            assert 'content_verification: "unverified"' in rendered
        (ROOT / "examples" / f"example-report-0.1.3.{suffix}").write_text(rendered)
