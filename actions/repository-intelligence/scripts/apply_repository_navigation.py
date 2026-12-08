# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Compose an explicitly selected public organization return destination.

This is a consumer presentation setting, not a repository/site registry. It
does not discover a host, collect source evidence, or authorize publication.
"""

from __future__ import annotations

import argparse
import html
import ipaddress
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

SCHEMA = "egohygiene.relay.repository-intelligence-navigation/v1"
RECEIPT = "organization-navigation.json"
ASSET = "organization-navigation.js"
STYLESHEET = "organization-navigation.css"
REPOSITORY = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9_.-]+")
SHARED_QUERY = {"q", "state", "evidence", "entity"}
VIEWS = {"intelligence", "now", "roadmap", "decisions", "journey", "dependencies", "health",
         "releases", "work", "search", "compare", "audits", "hygiene", "sanity", "diagnostics",
         "distribution", "identity_intelligence", "dashboard"}


def require(condition, message="Organization navigation is incompatible"):
    if not condition:
        raise ValueError(message)


def organization_url(value: str) -> str:
    require(isinstance(value, str) and 0 < len(value) <= 2048
            and not re.search(r"[\s%\\\x00-\x1f\x7f]", value))
    try:
        parsed = urlsplit(value)
        require(parsed.port is None)
        require(parsed.scheme == "https" and parsed.netloc == parsed.hostname
                and not parsed.username and not parsed.password and not parsed.query and not parsed.fragment)
        host = parsed.hostname
        require(host is not None and "." in host and len(host) <= 253
                and all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label) for label in host.split(".")))
        try:
            ipaddress.ip_address(host)
        except ValueError:
            pass
        else:
            require(False)
        require(not re.search(r"(?:^|\.)(?:localhost|local|internal|test|invalid|example|onion|home|lan|corp|intranet|arpa)$", host))
        require(not re.search(r"(?:^|\.)(?:[0-9]+|0x[a-f0-9]+)$", host))
        require(re.fullmatch(r"/(?:[A-Za-z0-9_.-]+/)*intelligence/", parsed.path)
                and all(part not in {".", "..", ".git"} for part in parsed.path.split("/")))
    except (ValueError, TypeError) as error:
        raise ValueError("Organization navigation must select one canonical public HTTPS Intelligence URL") from error
    return value


def return_href(base: str, repository: str, view: str) -> str:
    organization_url(base)
    require(isinstance(repository, str) and REPOSITORY.fullmatch(repository)
            and all(part not in {".", "..", ".git"} for part in repository.split("/")))
    require(view in VIEWS)
    return base + "?" + urlencode({"repository": repository, "view": view})


def admitted_return(value: str, selection: dict | None) -> bool:
    """Admit only the selected exact route and bounded shared context."""
    if selection is None:
        return False
    try:
        parsed = urlsplit(value)
        require(organization_url(urlunsplit((parsed.scheme, parsed.netloc, parsed.path, "", "")))
                == selection["organization_dashboard_url"])
        require(not parsed.fragment and len(parsed.query) <= 4096 and "%" not in parsed.netloc)
        raw_keys = [part.split("=", 1)[0] for part in parsed.query.split("&")]
        require(all(re.fullmatch(r"[a-z][a-z-]*", key) for key in raw_keys))
        query = parse_qsl(parsed.query, keep_blank_values=True, strict_parsing=True, max_num_fields=6)
        require(len(query) == len({key for key, unused in query}))
        values = dict(query)
        require(set(values) <= {"repository", "view", *SHARED_QUERY}
                and values.get("repository") == selection["repository"] and values.get("view") in VIEWS)
        for key, item in query:
            require(0 < len(item) <= 512 and not re.search(r"[\\\x00-\x1f\x7f]", item)
                    and not re.search(r"%[a-fA-F0-9]{2}", item))
        return True
    except (ValueError, KeyError, TypeError):
        return False


def selection(output: Path, repository: str | None = None) -> dict | None:
    path = output / RECEIPT
    if not path.exists():
        require(not any((output / asset).exists() for asset in (ASSET, STYLESHEET)),
                "Organization navigation asset lacks its explicit selection")
        return None
    require(not path.is_symlink() and path.is_file() and path.stat().st_size < 8192)
    def pairs(items):
        result = {}
        for key, item in items:
            require(key not in result)
            result[key] = item
        return result
    value = json.loads(path.read_bytes(), object_pairs_hook=pairs)
    require(isinstance(value, dict) and set(value) == {"schema", "repository", "visibility", "organization_dashboard_url"}
            and value["schema"] == SCHEMA and value["visibility"] == "public"
            and isinstance(value["repository"], str) and REPOSITORY.fullmatch(value["repository"])
            and (repository is None or value["repository"] == repository))
    organization_url(value["organization_dashboard_url"])
    for name in (ASSET, STYLESHEET):
        asset = output / name
        require(not asset.is_symlink() and asset.is_file())
        require(asset.read_bytes() == (Path(__file__).resolve().parents[1] / "assets" / name).read_bytes())
    return value


def bundle_files(output: Path, repository: str | None = None) -> set[str]:
    return {RECEIPT, ASSET, STYLESHEET} if selection(output, repository) is not None else set()


def decorate_page(content: bytes, relative: str, selected: dict) -> bytes:
    """Compose one exact optional transport decoration over canonical HTML."""
    require(selected.get("visibility") == "public")
    base = organization_url(selected["organization_dashboard_url"])
    repository = selected["repository"]
    view = "intelligence" if relative == "index.html" else relative.split("/", 1)[0]
    view = "identity_intelligence" if view == "identity" else view
    if view not in VIEWS:
        view = "intelligence"  # Brand gallery belongs to the repository overview.
    href = return_href(base, repository, view)
    prefix = posixpath.relpath(".", posixpath.dirname(relative) or ".")
    prefix = "" if prefix == "." else prefix + "/"
    content = content.decode("utf-8")
    body = re.search(r"<body(?:\s[^>]*)?>", content)
    require(body is not None and content.count("</body>") == 1 and content.count("</head>") == 1)
    link = ('<nav class="ri-organization-return" aria-label="Organization navigation">'
            '<a data-organization-return data-organization-dashboard="' + html.escape(base, quote=True)
            + '" data-source-repository="' + html.escape(repository, quote=True)
            + '" data-organization-view="' + view + '" href="' + html.escape(href, quote=True)
            + '">Organization overview <span aria-hidden="true">↗</span></a></nav>')
    content = content[:body.end()] + link + content[body.end():]
    content = content.replace("</head>", '<link rel="stylesheet" href="' + prefix + STYLESHEET + '"></head>')
    content = content.replace("</body>", '<script defer src="' + prefix + ASSET + '"></script></body>')
    return content.encode("utf-8")


def apply_navigation(repository_root: Path, output_root: Path, repository: str, visibility: str,
                     dashboard_url: str) -> dict:
    require(visibility == "public", "Public organization navigation requires a public consumer")
    base = organization_url(dashboard_url)
    root = repository_root.resolve(strict=True)
    output = output_root.absolute()
    require(".." not in output.parts and output != root and root in output.parents and output.is_dir())
    current = root
    for part in output.relative_to(root).parts:
        current /= part
        require(not current.is_symlink(), "Organization navigation output cannot contain symbolic links")
    require(not any((output / asset).exists() for asset in (RECEIPT, ASSET, STYLESHEET)))
    pages = {}
    for page in sorted(output.rglob("*.html")):
        require(not page.is_symlink() and page.stat().st_size <= 16 * 1024 * 1024 and len(pages) < 256)
        relative = page.relative_to(output).as_posix()
        pages[page] = decorate_page(page.read_bytes(), relative,
            {"repository": repository, "visibility": "public", "organization_dashboard_url": base})
    require(pages)
    receipt = {"schema": SCHEMA, "repository": repository, "visibility": "public", "organization_dashboard_url": base}
    for page, content in pages.items():
        page.write_bytes(content)
    for name in (ASSET, STYLESHEET):
        (output / name).write_bytes((Path(__file__).resolve().parents[1] / "assets" / name).read_bytes())
    (output / RECEIPT).write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--repository-visibility", required=True)
    parser.add_argument("--organization-dashboard-url", required=True)
    args = parser.parse_args()
    apply_navigation(args.repository_root, args.output_root, args.repository, args.repository_visibility,
                     args.organization_dashboard_url)


if __name__ == "__main__":
    main()
