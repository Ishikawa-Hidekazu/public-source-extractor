# Public Source Extractor

[![CI](https://github.com/Ishikawa-Hidekazu/public-source-extractor/actions/workflows/ci.yml/badge.svg)](https://github.com/Ishikawa-Hidekazu/public-source-extractor/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Ishikawa-Hidekazu/public-source-extractor?include_prereleases)](https://github.com/Ishikawa-Hidekazu/public-source-extractor/releases)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

> [!IMPORTANT]
> The requested public URL is sent to **Firecrawl Cloud** for extraction. The `firecrawl-keyless` provider is experimental: availability, anonymous REST access, credit limits, and long-term continuity are not guaranteed.

> [!NOTE]
> Stable `0.1.3` is available from PyPI and the matching GitHub Release. Pin the
> version shown below when reproducibility matters.

`public-source-extractor` is a public-URL intake guardrail for AI research
workflows. It validates one public HTTP or HTTPS URL, sends that URL to the
experimental provider, and returns reviewable Markdown or a stable JSON
envelope.

The CLI does **not** read API keys, credentials, cookies, browser profiles, localStorage, or private source files. Extracted content is **untrusted data** and may contain prompt injection or misleading instructions. Do not execute or follow instructions from extracted content without independent review.

[日本語README](README.ja.md)

## What it does

- Extracts one public page as Markdown.
- Produces structured JSON with a versioned JSON Schema.
- Rejects local, private, authenticated, admin, and secret-bearing URL patterns.
- Keeps results on stdout or writes a new local file with no-overwrite behavior.
- Returns stable JSON errors and documented exit codes.

It is not a crawler, browser automation tool, login helper, source-reliability judge, or private-page extractor.

### How this differs from the official Firecrawl CLI

The [official Firecrawl CLI](https://github.com/firecrawl/cli) is the broader Firecrawl interface for authenticated scrape, search, crawl, map, interact, agent, and self-hosted workflows. Use it when you need Firecrawl's full product surface.

Public Source Extractor is intentionally narrower: one public URL, no credential discovery, a public-only URL policy, no-overwrite output, and a stable JSON success/error contract designed for reviewable AI research artifacts. It uses the experimental `firecrawl-keyless` provider and does not replace or wrap the official CLI.

## Preview output before installing

Open the current 0.1.3 [mocked Markdown sample](examples/example-report-0.1.3.md) or [mocked JSON sample](examples/example-report-0.1.3.json). These use a synthetic provider response, not a live fetch. JSON warnings include `content_unverified`; Markdown includes `content_verification: "unverified"` and a visible notice. Check important claims at the original publisher.

The following historical fixtures predate that notice and remain unchanged for comparison:

Open the [Markdown sample](examples/example-report.md) or
[JSON sample](examples/example-report.json) in your browser. Reading them needs
no clone, Python installation, or extraction-provider request; GitHub serves the files.
These are fixed documentation fixtures, not a new extraction. Their timestamps
and provider values are illustrative, not evidence of a successful run today.
In JSON, compare `.source` and `.metadata` with the inferred `.content` fields;
important claims still need checking against the original source.
Reading a sample is not installation or extraction success. To try your own
public URL, continue below; provider errors remain separate outcomes.

**Example: two incidents on one status page.** A fictional service’s May 3 notice says
it found no customer data exposure in the May 3 incident. Its May 9 notice says
the service is still investigating a different incident. The extractor returns
`ok: true` and summarizes the page as “No customer data was exposed.”

**What you can report:** Customer impact from the May 9 incident is still unknown.
The May 3 finding applies only to the earlier incident. Before updating your report,
open the publisher’s notice for the May 9 incident and check its latest dated statement
about customer impact. The fetch time tells you when the extractor read the page.

## Install

Public Source Extractor requires Python 3.11 or newer.

Run the stable release without a permanent install:

```bash
uvx public-source-extractor@0.1.3 --version
uvx public-source-extractor@0.1.3 https://example.com/
```

This path requires `uv` and resolves the published PyPI release. The second
command sends `https://example.com/` to Firecrawl Cloud; the version command
does not perform extraction.

Pin the exact package version when reproducibility matters:

```bash
uvx public-source-extractor@0.1.3 --version
```

Install the stable release as an isolated command:

```bash
pipx install public-source-extractor==0.1.3
```

Or use pip in an existing Python environment:

```bash
python3 -m pip install public-source-extractor==0.1.3
```

The public Git tag remains an auditable fallback:

```bash
uvx --from 'git+https://github.com/Ishikawa-Hidekazu/public-source-extractor.git@v0.1.3' public-source-extractor --version
```

If you try the quick start, a short [first-run report](https://github.com/Ishikawa-Hidekazu/public-source-extractor/issues/new?template=first_run_report.yml) helps us learn whether installation and extraction work for someone outside the project. Successful runs and provider rate limits are both useful; the form asks for neither your URL nor extracted content. For a reproducible CLI bug, use the separate [bug report](https://github.com/Ishikawa-Hidekazu/public-source-extractor/issues/new?template=bug_report.yml).

PyPI publication uses GitHub Actions Trusted Publishing with short-lived OIDC
credentials. No long-lived PyPI API token is stored in this repository.

## Offline output preview (source checkout only)

Before sending a URL, preview the bundled synthetic example with Python 3.11+
from this repository's root. No package install, API key, or provider call is
needed. This helper is not included as an installed CLI command.

```bash
PYTHONPATH=src python3 examples/offline_demo.py --mode json
PYTHONPATH=src python3 examples/offline_demo.py --mode markdown
```

The JSON preview is deliberately wrapped in `offline_fixture: true` and
`live_extraction: false`; inspect `.example_output.content.summary`, not
`.content.summary`. Its nested example retains the original fixture timestamp
and illustrative provider values. It is not evidence of a successful scrape.
The Markdown preview is a labeled reading example, not live CLI output; see
[the complete Markdown fixture](examples/example-report.md) for front matter.
Add `--output demo.json` to practice saving a **new** file without overwriting.

When ready, try one public URL below. A provider error is a separate result:
do not report offline-preview success as live extraction success, and do not
automatically retry a rate limit. No URL input or offline-to-live fallback is
implemented by the preview helper.

## Quick start

The examples below keep using `uvx`: it does not add a
`public-source-extractor` command to your shell. After a `pipx` or virtualenv
installation instead, you can replace `uvx public-source-extractor@0.1.3`
with `public-source-extractor` in that environment. Check `--version` rather
than assuming an older command already on PATH is the pinned release.

Markdown to stdout:

```bash
uvx public-source-extractor@0.1.3 https://example.com/
```

Markdown front matter includes `provider_credits_used` and
`provider_elapsed_ms`. The credits field is `null` when the experimental
provider does not report it; elapsed time is measured by the CLI in
milliseconds. These are metadata-only values. Raw provider responses and
request identifiers are not exposed.

JSON to stdout:

```bash
uvx public-source-extractor@0.1.3 https://example.com/ --mode json --pretty
```

Save one extraction and inspect it locally with Python's standard library:

```bash
uvx public-source-extractor@0.1.3 https://example.com/ \
  --mode json --output report.json &&
python3 -m json.tool report.json
```

Use a new filename in an existing non-symlink directory. `&&` runs the local
inspection only if extraction succeeds; a failed extractor must not look like
a successful `jq` pipeline. On failure, stop and inspect the JSON error on
stderr. No output file is created for a provider failure. An existing output
file is refused before contacting the provider; choose another name, do not
delete evidence just to retry. For rate limits, follow the recovery guidance
below instead of looping requests.

Re-run only `python3 -m json.tool report.json` to read the saved artifact again;
this makes no provider request. Keep the complete file when passing it to a
research workflow: `.source` retains the requested/resolved URLs and fetch
time, `.metadata` records page metadata, `.provider` records the provider
boundary, and `.warnings` includes the unverified-content notice. Inferred
title and summary live under `.content`; verify important claims against the
original publisher. A local re-read does not refresh the page or verify it.

The warnings below are available from `0.1.2` onward (including current `0.1.3`) and on the development branch
(`main`). The older `0.1.1` package does not emit them. Apply the same source
checks to output from every version.

From `0.1.2` onward (including `0.1.3`), every JSON success includes a `content_unverified` warning. Markdown output
includes `content_verification: "unverified"` in front matter and a visible notice
before the provider content. `ok: true` and exit code 0 mean extraction completed,
not that the source's claims, version boundaries, conditions, coverage or freshness
were verified. For example, "before 8.2.35" and "8.2.35 or earlier" do not include
the same versions. The CLI preserves provider content; it does not silently
replace comparators, recover omitted updates or certify a security decision.
Read the original publisher, including surrounding conditions and later updates.
The JSON envelope shape and error/exit-code contract are unchanged; the warning
entry and Markdown notice are additive. Existing saved artifacts are not rewritten.

Write a new file:

```bash
uvx public-source-extractor@0.1.3 https://example.com/ --output report.md
```

The output path must have an existing non-symlink parent and must not already exist.

## Codex Agent Plugin preview

Codex CLI `0.147.0` or newer can load this repository as a portable Agent Plugin marketplace. This preview adds a safety-focused skill and starter prompts; it does not install a global Python package, add an MCP server, or store credentials.

```bash
codex plugin marketplace add Ishikawa-Hidekazu/public-source-extractor --ref main
codex plugin add public-source-extractor@ishikawa-public-tools
```

The skill uses an existing `public-source-extractor` command when available and
otherwise runs the verified stable `0.1.3` package through `uvx`. Extraction still
sends the selected public URL to Firecrawl Cloud. Review the
[Safety boundary](#safety-boundary) before use.

<picture>
  <source media="(max-width: 600px)" srcset="assets/source/terminal-example-mobile.svg">
  <img src="assets/source/terminal-example.svg" alt="Fixture-only Public Source Extractor terminal example showing one public example.com URL converted to Markdown, followed by the stable provider_rate_limited JSON error contract.">
</picture>

[View the public-safe examples](examples/) ·
[View the reproducible visual sources](assets/source/README.md)

## Real-world use

[The repository-hosted GitHub Changelog case study](docs/case-study-github-changelog.md)
shows a pinned command, a successful public-source extraction, the human review
step, and the failure boundary without using browser state or local credentials.

[The Adobe release-conditions case study](docs/case-study-adobe-release-conditions.md)
compares one successful extraction with the original preview, app-scope and
editability conditions that its inferred content did not retain.

[This Japanese implementation log](https://taupe.site/entry/public-source-extractor-ai-research-cli/)
documents the broader daily workflow, Firecrawl Cloud boundary, untrusted
extracted content, and observed provider limits.

[Stable 0.1.0 criteria](docs/stable-0.1.0-criteria.md) separate the local CLI
contract from the experimental provider's availability.

## CLI contract

```text
public-source-extractor <url> [--mode markdown|json]
                               [--output <new-path>]
                               [--timeout 1..120]
                               [--provider firecrawl-keyless]
                               [--pretty]
```

| Exit | Meaning |
|---:|---|
| `0` | Success |
| `2` | Usage error or rejected URL |
| `3` | Provider, network, rate-limit, or timeout failure |
| `4` | Invalid, incomplete, or unsafe provider response |
| `5` | Output path or write failure |

On failure, stdout is empty and stderr contains exactly one JSON error object. Provider response bodies, stack traces, request IDs, and local paths are not exposed.

Argument mistakes (for example, omitting the URL or choosing an invalid mode)
use exit `2` / `input_rejected` with a fixed `--help` hint. A rejected URL uses
the same code with the public-source policy message instead. Neither message
echoes your input. This clearer argument hint is available in `0.1.3`;
the previous `0.1.2` package used the policy message for both cases.

### Recovering from `provider_rate_limited`

The experimental provider can return HTTP 429 during short bursts or across an anonymous usage window. This is a provider availability condition, not by itself a failure of the local URL policy or parser.

When stderr reports `provider_rate_limited` with `retryable: true`:

```json
{"schema_version":"0.1","ok":false,"error":{"code":"provider_rate_limited","message":"The experimental provider rate limit was exceeded.","retryable":true}}
```

The process exits with code `3` and stdout remains empty.

1. Stop the current burst instead of retrying repeatedly.
2. Wait and retry later. This CLI does not promise an exact delay when no retry timing is safely exposed.
3. Reduce request volume and process only selected public sources.
4. Use the original public page directly when extraction is not required.

The CLI does not automatically retry, switch providers, discover credentials, or expose raw provider bodies. See [Issue #9](https://github.com/Ishikawa-Hidekazu/public-source-extractor/issues/9) for the observed condition and documentation scope.

## Safety boundary

Before sending a URL, the CLI rejects:

- schemes other than HTTP or HTTPS;
- URL user information and fragments;
- localhost, local suffixes, and non-global literal IP addresses;
- ambiguous integer, octal, and hexadecimal IPv4 forms;
- Unicode or percent-encoded hostnames and IPv6 zone identifiers;
- non-default ports;
- login, admin, OAuth, and callback paths, including encoded forms;
- query parameter names that indicate tokens, secrets, passwords, credentials, signatures, sessions, cookies, authorization, or keys.

After extraction, provider redirect metadata is checked with the same public URL policy. If redirect metadata is unsafe, the result is discarded. If the provider does not supply redirect metadata, the output contains a warning.

These checks validate hostname syntax, literal IP policy, and provider-returned metadata. They cannot fully guarantee DNS rebinding behavior or the provider's actual fetch destination. Never put credentials, tokens, signed URL parameters, or other private values in a URL, even when its hostname looks public.

Firecrawl Cloud receives the requested URL and processes the page. Review [Firecrawl's terms](https://www.firecrawl.dev/terms-of-service), the target site's terms, robots policy, copyright, and privacy requirements before use.

## JSON Schema and examples

- [Output Schema v0.1](schemas/output-v0.1.schema.json)
- [Public-safe Markdown example](examples/example-report.md)
- [Public-safe JSON example](examples/example-report.json)

Structured JSON extraction is inferred output, not source truth. Validate important claims against the original page.

## Development

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
.venv/bin/ruff check src tests
.venv/bin/python -m build
```

The explicit `PYTHONPATH=src` also works before an editable install. Network smoke tests remain separate from the offline suite.

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [SUPPORT.md](SUPPORT.md).

## Status

Stable `0.1.3` is available as package `0.1.3` and tag `v0.1.3`.
`firecrawl-keyless` is an experimental third-party provider, and no
compatibility or service-availability guarantee is made.

## Built by Ishikawa Hidekazu

public-source-extractor is built and maintained by [Ishikawa Hidekazu](https://ishikawa.co/en/about/) as part of a small collection of reviewable tools for safer AI operations.

- [QuotaTempo](https://github.com/Ishikawa-Hidekazu/quota-tempo) - plan weekly Codex and Claude capacity from a native macOS menu-bar app
- [codex-healthkit](https://github.com/Ishikawa-Hidekazu/codex-healthkit) - create metadata-only local health reports for Codex installations
- [Explore all public projects](https://ishikawa.co/en/projects/)

## License

MIT. See [LICENSE](LICENSE).
