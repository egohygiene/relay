# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT

"""Apply explicitly selected public Identity web outputs to a static subtree.

Identity owns the compiler manifest and public Brand Kit model. This adapter
selects no artwork, never reads .identity/, and never fetches or executes it.
The small receipt is transport evidence, not an Identity approval or registry.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import importlib.util
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import struct
from typing import Any
import xml.etree.ElementTree as ET

RECEIPT = "brand/selection.json"
RECEIPT_SCHEMA = "egohygiene.relay.repository-intelligence-identity/v1"
IDENTIFIER = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SHA256 = re.compile(r"[0-9a-f]{64}")
PATH = re.compile(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*")
MAX_IMAGE_BYTES = 4 * 1024 * 1024
MAX_TOTAL_BYTES = 16 * 1024 * 1024
MAX_IMAGES = 64
_navigation_spec = importlib.util.spec_from_file_location("identity_navigation_composition",
    Path(__file__).with_name("apply_repository_navigation.py"))
navigation_composition = importlib.util.module_from_spec(_navigation_spec)
_navigation_spec.loader.exec_module(navigation_composition)
MEDIA = {"image/svg+xml": ".svg", "image/png": ".png"}
FAVICONS = {"web-favicon-svg": ("image/svg+xml", "any"),
            "web-favicon-32": ("image/png", "32x32"),
            "web-favicon-64": ("image/png", "64x64")}
PWA = {"pwa-icon-192": ("192x192", "any"),
       "pwa-icon-512": ("512x512", "any"),
       "pwa-maskable-512": ("512x512", "maskable")}
SVG_ELEMENTS = {"svg", "g", "defs", "title", "desc", "path", "rect", "circle", "ellipse",
                "line", "polyline", "polygon", "linearGradient", "radialGradient", "stop",
                "clipPath", "mask", "filter", "feGaussianBlur", "text", "tspan", "use"}


class IdentityInputError(ValueError):
    """The explicit selected public pack cannot be safely composed."""


def require(condition: Any, message: str = "Identity selection is incompatible") -> None:
    if not condition:
        raise IdentityInputError(message)


def digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def safe_path(value: Any) -> str:
    require(isinstance(value, str) and len(value) <= 512 and PATH.fullmatch(value),
            "Identity paths must be portable relative files")
    require(all(part not in {".", ".."} for part in value.split("/")))
    return value


def local_file(root: Path, relative: str, maximum: int) -> bytes:
    safe_path(relative)
    current = root
    for part in PurePosixPath(relative).parts:
        current /= part
        require(not current.is_symlink(), "Identity inputs cannot contain symbolic links")
    require(current.is_file() and current.stat().st_size <= maximum,
            "Identity file is unavailable or exceeds its byte bound")
    return current.read_bytes()


def object_bytes(value: bytes) -> dict[str, Any]:
    def pairs(items):
        result = {}
        for key, item in items:
            require(key not in result, "Identity JSON contains duplicate keys")
            result[key] = item
        return result

    try:
        result = json.loads(value, object_pairs_hook=pairs,
                            parse_constant=lambda _value: require(False))
    except (UnicodeError, ValueError, TypeError) as error:
        raise IdentityInputError("Identity input must be bounded UTF-8 JSON") from error
    require(isinstance(result, dict))
    return result


def safe_image(value: bytes, media: str) -> None:
    require(0 < len(value) <= MAX_IMAGE_BYTES)
    if media == "image/png":
        require(value.startswith(b"\x89PNG\r\n\x1a\n") and len(value) >= 33
                and value[12:16] == b"IHDR", "Identity PNG header is invalid")
        width, height = struct.unpack(">II", value[16:24])
        require(0 < width <= 8192 and 0 < height <= 8192, "Identity PNG dimensions exceed bounds")
        return
    require(media == "image/svg+xml")
    try:
        text = value.decode("utf-8")
    except UnicodeError as error:
        raise IdentityInputError("Identity SVG must contain UTF-8 source bytes") from error
    require("\0" not in text and "<!" not in text and "<?" not in text,
            "Identity SVG declarations and processing instructions are unsupported")
    try:
        root = ET.fromstring(value)
    except (ET.ParseError, ValueError) as error:
        raise IdentityInputError("Identity SVG is malformed") from error
    require(root.tag == "{http://www.w3.org/2000/svg}svg", "Identity SVG namespace is invalid")
    nodes = list(root.iter())
    require(len(nodes) <= 4096, "Identity SVG exceeds its element bound")
    pending = [(root, 1)]
    while pending:
        parent, depth = pending.pop()
        require(depth <= 64, "Identity SVG exceeds its nesting bound")
        pending.extend((child, depth + 1) for child in parent)
    for node in nodes:
        require(node.tag.startswith("{http://www.w3.org/2000/svg}")
                and node.tag.split("}")[-1] in SVG_ELEMENTS,
                "Identity SVG contains an unsupported element")
        for key, text in node.attrib.items():
            name = key.split("}")[-1].lower()
            require(not name.startswith("on") and name not in {"base", "src", "style"},
                    "Identity SVG contains an active attribute")
            require("\\" not in text, "Identity SVG CSS escapes are unsupported")
            require(not re.search(r"(?:javascript\s*:|data\s*:|https?\s*:|//|@import|expression\s*\()", text, re.I),
                    "Identity SVG contains an external or active reference")
            if name == "href":
                require(re.fullmatch(r"#[A-Za-z_][A-Za-z0-9_.:-]*", text),
                        "Identity SVG references must remain inside the image")
            for target in re.findall(r"url\s*\((.*?)\)", text, re.I):
                require(re.fullmatch(r"#[A-Za-z_][A-Za-z0-9_.:-]*", target),
                        "Identity SVG paint references must remain inside the image")


def target_image(value: bytes, media: str, target: str) -> None:
    safe_image(value, media)
    if target in FAVICONS:
        require(media == FAVICONS[target][0], "Identity favicon media type is incompatible")
    if target in PWA or target in {"web-favicon-32", "web-favicon-64"}:
        require(media == "image/png")
        size = int(target.rsplit("-", 1)[-1])
        require(struct.unpack(">II", value[16:24]) == (size, size),
                "Identity native icon dimensions do not match its selected target")


def select_pack(repository_root: Path, manifest_path: str, model_path: str,
                repository: str) -> tuple[dict[str, Any], dict[str, bytes]]:
    """Retain only matching public selected downloads from the native pair."""
    manifest_bytes = local_file(repository_root, manifest_path, 2 * 1024 * 1024)
    model_bytes = local_file(repository_root, model_path, 4 * 1024 * 1024)
    manifest, model = object_bytes(manifest_bytes), object_bytes(model_bytes)
    require(set(manifest) == {"schema", "projectId", "sourceDigest", "planDigest", "outputs", "adapters", "evidence"})
    require(isinstance(manifest.get("planDigest"), str) and SHA256.fullmatch(manifest["planDigest"])
            and isinstance(manifest.get("adapters"), list) and isinstance(manifest.get("evidence"), list))
    require({"schema", "projectId", "project", "release", "tokens", "assets", "guidance", "support", "packages"}
            <= set(model) <= {"schema", "projectId", "project", "release", "tokens", "assets", "guidance", "support", "packages",
                             "downloads", "designSystem", "pressKit"})
    require(manifest.get("schema") == "identity.compiler-manifest/v1")
    require(model.get("schema") == "identity.brand-kit-view-model/v1")
    project_id = manifest.get("projectId")
    require(isinstance(project_id, str) and IDENTIFIER.fullmatch(project_id))
    source_digest = manifest.get("sourceDigest")
    require(isinstance(source_digest, str) and SHA256.fullmatch(source_digest))
    require(model.get("projectId") == project_id
            and model.get("project", {}).get("repository") == "https://github.com/" + repository
            and model.get("release", {}).get("sourceDigest") == source_digest,
            "Identity public model must match the compiler source and consumer repository")
    require(set(model["project"]) == {"displayName", "repository", "tagline"}
            and set(model["release"]) == {"version", "profileVersion", "sourceDigest", "immutableId", "status"}
            and model["release"]["immutableId"] == "sha256:" + source_digest
            and model["release"]["status"] in {"generated", "approved", "published", "superseded"})
    outputs = manifest.get("outputs")
    assets = model.get("assets")
    downloads = model.get("downloads")
    require(isinstance(outputs, list) and len(outputs) <= 512
            and isinstance(assets, list) and len(assets) <= 256
            and isinstance(downloads, list) and len(downloads) <= 256)
    output_by_id, asset_by_id = {}, {}
    for output in outputs:
        require(isinstance(output, dict) and set(output) == {"targetId", "profile", "path", "mediaType",
                    "adapterId", "adapterVersion", "inputFingerprint", "sha256", "bytes"})
        require(all(isinstance(output[field], str) and output[field] for field in
                    ("targetId", "profile", "path", "mediaType", "adapterId", "adapterVersion")))
        require(SHA256.fullmatch(output["inputFingerprint"]) and SHA256.fullmatch(output["sha256"])
                and type(output["bytes"]) is int and output["bytes"] >= 0)
        require(output["targetId"] not in output_by_id, "Identity outputs repeat a target")
        output_by_id[output["targetId"]] = output
    for asset in assets:
        require(isinstance(asset, dict) and isinstance(asset.get("id"), str)
                and asset["id"] not in asset_by_id)
        asset_by_id[asset["id"]] = asset
    pack_root = PurePosixPath(manifest_path).parent
    files, records, ids, paths = {}, [], set(), set()
    for download in downloads:
        require(isinstance(download, dict) and set(download) == {"id", "label", "path", "mediaType", "profile",
                                                                "sourceAssetId", "sourceSha256", "dimensions"})
        media = download.get("mediaType")
        if media not in MEDIA:
            continue
        target = download.get("id")
        require(isinstance(target, str) and IDENTIFIER.fullmatch(target) and target not in ids)
        ids.add(target)
        path = safe_path(download.get("path"))
        require(path not in paths and Path(path).suffix == MEDIA[media])
        paths.add(path)
        asset = asset_by_id.get(download.get("sourceAssetId"))
        require(asset is not None and asset.get("availability") in {"generated-download", "embedded-source"}
                and asset.get("sha256") == download.get("sourceSha256")
                and isinstance(asset.get("sha256"), str) and SHA256.fullmatch(asset["sha256"]),
                "Identity download requires its matching selected public master")
        require(isinstance(asset.get("text"), str) and digest(asset["text"].encode()) == asset["sha256"],
                "Identity selected master bytes must match their public source hash")
        output = output_by_id.get(target)
        require(output is not None and output.get("profile") == download.get("profile")
                and output.get("mediaType") == media
                and output.get("path") == str(pack_root / path),
                "Identity download must match its native compiler output")
        content = local_file(repository_root, safe_path(output["path"]), MAX_IMAGE_BYTES)
        require(type(output.get("bytes")) is int and output["bytes"] == len(content)
                and output.get("sha256") == digest(content), "Identity output checksum or size does not match")
        target_image(content, media, target)
        destination = "brand/" + target + MEDIA[media]
        files[destination] = content
        label = download.get("label")
        require(isinstance(label, str) and 0 < len(label) <= 240
                and not any(ord(character) < 32 for character in label))
        records.append({"target_id": target, "path": destination, "media_type": media,
                        "sha256": digest(content), "bytes": len(content), "label": label})
    require(0 < len(files) <= MAX_IMAGES and sum(map(len, files.values())) <= MAX_TOTAL_BYTES)
    require(any(record["target_id"] in FAVICONS for record in records),
            "Selected public Identity web profile must supply a favicon")
    receipt = {"schema": RECEIPT_SCHEMA, "repository": repository, "project_id": project_id,
               "source_digest": source_digest, "compiler_manifest_sha256": digest(manifest_bytes),
               "public_model_sha256": digest(model_bytes), "images": sorted(records, key=lambda item: item["path"])}
    return receipt, files


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


def icon_links(images: list[dict], prefix: str) -> str:
    links = []
    for image in images:
        target = image["target_id"]
        path = html.escape(prefix + image["path"], quote=True)
        if target in FAVICONS:
            media, sizes = FAVICONS[target]
            require(image["media_type"] == media)
            links.append(f'<link rel="icon" type="{media}" sizes="{sizes}" href="{path}">')
        if target == "pwa-icon-192":
            links.append(f'<link rel="apple-touch-icon" sizes="192x192" href="{path}">')
    if any(image["target_id"] in PWA for image in images):
        links.append(f'<link rel="manifest" href="{html.escape(prefix)}brand/site.webmanifest">')
    return "\n    ".join(links)


def derived_files(receipt: dict[str, Any], images: dict[str, bytes]) -> dict[str, bytes]:
    files = dict(images)
    files[RECEIPT] = json_bytes(receipt)
    pwa = [{"src": Path(image["path"]).name, "type": "image/png",
            "sizes": PWA[image["target_id"]][0], "purpose": PWA[image["target_id"]][1]}
           for image in receipt["images"] if image["target_id"] in PWA]
    if pwa:
        files["brand/site.webmanifest"] = json_bytes({"name": receipt["repository"] + " Intelligence",
            "id": "../", "start_url": "../", "scope": "../", "display": "browser", "icons": pwa})
    cards = "".join('<li><figure><img src="' + html.escape(Path(image["path"]).name, quote=True)
                    + '" alt="" width="160" height="160" loading="lazy" decoding="async"><figcaption><a download href="'
                    + html.escape(Path(image["path"]).name, quote=True) + '">'
                    + html.escape(image["label"]) + '</a><br><code>' + html.escape(image["target_id"])
                    + '</code></figcaption></figure></li>' for image in receipt["images"])
    gallery = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Identity pack · ' + html.escape(receipt["repository"]) + '</title>'
        + icon_links(receipt["images"], "../") + '<link rel="stylesheet" href="../site.css"></head>'
        '<body><main class="ri-page"><h1>Identity pack</h1><p>Public selected image outputs from the consumer’s '
        'Identity Brand Kit. Labels are owner supplied; no additional logo roles or variants are inferred.</p>'
        '<p><a href="../">Repository overview</a> · <a href="selection.json">Source and byte bindings</a></p>'
        '<ul class="ri-overview-grid">' + cards + '</ul></main></body></html>')
    files["brand/identity-pack.html"] = gallery.encode()
    return files


def decorate_page(content: str, relative: str, receipt: dict[str, Any]) -> bytes:
    """Reuse a verified native selection when one canonical page is replaced."""
    prefix = posixpath.relpath(".", posixpath.dirname(relative) or ".")
    prefix = "" if prefix == "." else prefix + "/"
    content = re.sub(r'<link\b[^>]*\brel=["\'](?:icon|apple-touch-icon|manifest)["\'][^>]*>\s*', "", content)
    require(content.count("</head>") == 1, "Identity destination lacks one HTML head")
    content = content.replace("</head>", "    " + icon_links(receipt["images"], prefix) + "\n  </head>")
    if 'aria-label="Global navigation"' in content:
        link = ('<a class="ri-global-link" href="' + prefix + 'brand/identity-pack.html" '
                'aria-label="Identity pack" title="Identity pack"><span aria-hidden="true">◈</span></a>')
        content = content.replace('<nav aria-label="Global navigation">',
                                  '<nav aria-label="Global navigation">' + link, 1)
    mark = next((item for target in ("core-mark-svg", "web-favicon-svg", "web-favicon-64", "web-favicon-32")
                 for item in receipt["images"] if item["target_id"] == target), None)
    if mark is not None:
        content = content.replace('<span aria-hidden="true">EH</span><strong>Repository Intelligence</strong>',
            '<img src="' + prefix + mark["path"]
            + '" alt="" width="40" height="40"><strong>Repository Intelligence</strong>', 1)
    return content.encode("utf-8")


def apply_pack(repository_root: Path, output_root: Path, manifest_path: str, model_path: str,
               repository: str) -> dict[str, Any]:
    root = repository_root.resolve(strict=True)
    output = output_root.absolute()
    require(output != root and root in output.parents and output.is_dir())
    safe_path(output.relative_to(root).as_posix())
    require(output.name == "intelligence", "Identity output must be the generated Intelligence subtree")
    for part in output.relative_to(root).parts:
        root /= part
        require(not root.is_symlink(), "Identity output cannot contain symbolic links")
    require(not (output / "brand").exists(), "Identity output already contains a brand selection")
    receipt, images = select_pack(repository_root.resolve(), manifest_path, model_path, repository)
    files = derived_files(receipt, images)
    pages = {}
    for page in sorted(output.rglob("*.html")):
        require(not page.is_symlink())
        relative = page.relative_to(output).as_posix()
        pages[relative] = decorate_page(page.read_text(encoding="utf-8"), relative, receipt)
    require(pages, "Identity destination has no rendered pages")
    for name, value in {**files, **pages}.items():
        destination = output / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(value)
    return receipt


def bundle_files(output_root: Path, repository: str | None = None) -> set[str]:
    """Verify the closed derived payload when native bundle admission sees it."""
    if not (output_root / RECEIPT).exists():
        return set()
    receipt = object_bytes(local_file(output_root, RECEIPT, 128 * 1024))
    require(set(receipt) == {"schema", "repository", "project_id", "source_digest",
                            "compiler_manifest_sha256", "public_model_sha256", "images"})
    require(receipt["schema"] == RECEIPT_SCHEMA and (repository is None or receipt["repository"] == repository))
    for field in ("source_digest", "compiler_manifest_sha256", "public_model_sha256"):
        require(isinstance(receipt[field], str) and SHA256.fullmatch(receipt[field]))
    require(isinstance(receipt["project_id"], str) and IDENTIFIER.fullmatch(receipt["project_id"]))
    records = receipt["images"]
    require(isinstance(records, list) and 0 < len(records) <= MAX_IMAGES)
    images = {}
    for record in records:
        require(isinstance(record, dict) and set(record) == {"target_id", "path", "media_type", "sha256", "bytes", "label"})
        target, media = record["target_id"], record["media_type"]
        require(isinstance(target, str) and IDENTIFIER.fullmatch(target) and media in MEDIA)
        require(record["path"] == "brand/" + target + MEDIA[media] and record["path"] not in images)
        content = local_file(output_root, record["path"], MAX_IMAGE_BYTES)
        require(type(record["bytes"]) is int and record["bytes"] == len(content)
                and record["sha256"] == digest(content))
        target_image(content, media, target)
        require(isinstance(record["label"], str) and 0 < len(record["label"]) <= 240)
        images[record["path"]] = content
    require(sum(map(len, images.values())) <= MAX_TOTAL_BYTES)
    require(any(record["target_id"] in FAVICONS for record in records))
    files = derived_files(receipt, images)
    navigation = navigation_composition.selection(output_root, repository)
    for name, value in files.items():
        if navigation is not None and name.endswith(".html"):
            value = navigation_composition.decorate_page(value, name, navigation)
        require(local_file(output_root, name, MAX_IMAGE_BYTES) == value,
                "Identity derived payload does not match its retained selection")
    return set(files)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository-root", required=True)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--identity-manifest", required=True)
    parser.add_argument("--identity-model", required=True)
    args = parser.parse_args()
    try:
        apply_pack(Path(args.repository_root), Path(args.output_root), args.identity_manifest,
                   args.identity_model, args.repository)
    except (IdentityInputError, OSError, TypeError, KeyError) as error:
        raise SystemExit("Identity pack refused: " + str(error)) from error
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
