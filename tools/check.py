"""Check the shared design library or a separately installed copy, offline."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


DEFAULT = Path(__file__).resolve().parents[1] / "skills" / "design-library"
# Inline links, images and reference definitions. Ignore titles and URL fragments.
LINK = re.compile(r"(?:\]\(|^ {0,3}\[[^\]\n]+\]:)[ \t]*(<[^>\n]+>|[^\s)]+)", re.M)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_object(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), "Duplicate JSON key")
    return data


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def local_file(root, base, name):
    path = (base / name).resolve()
    require(not Path(name).is_absolute() and root in path.parents and path.is_file(),
            f"Missing or out-of-scope file {name!r} from {base}")
    return path


def check_links(root, files):
    guides = {p for p in files if p.name == "guide.md"}
    catalog = Counter()
    links = 0
    for path in sorted(files):
        if path.suffix.lower() != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        if path in guides:
            headings = re.findall(r"^## (Try it|Check)\s*$", text, re.M)
            require(headings == ["Try it", "Check"], f"Check section headings in {path}")
        for raw in LINK.findall(text):
            url = urlsplit(raw.strip("<>"))
            if url.scheme in {"https", "http", "mailto"}:
                continue
            require(not url.scheme and not url.netloc, f"Unsupported link {raw!r} in {path}")
            if not url.path:
                continue
            target = local_file(root, path.parent, unquote(url.path))
            links += 1
            if path == root / "catalog.md" and target.name == "guide.md":
                catalog[target] += 1
    require(guides and (root / "catalog.md") in files, "Missing catalog or guides")
    for path in sorted(guides | set(catalog)):
        require(path in guides and catalog[path] == 1,
                f"Expected one catalog link to {path}, found {catalog[path]}")
    return len(guides), links


def check_curated(curated, files):
    for path in sorted(files):
        if curated not in path.parents:
            continue
        require(path.suffix in {".md", ".tsv", ".json"} and not path.stat().st_mode & 0o111,
                f"Unexpected file type or executable mode in {path}")
        text = path.read_text(encoding="utf-8")
        for char in text:
            if not char.isprintable() and char not in "\t\n":
                raise ValueError(f"Invisible character U+{ord(char):04X} in {path}")

    colors = read_json(curated / "flexoki/palette.json")
    require(isinstance(colors, dict) and len(colors) == 119, "Expected 119 Flexoki colours")
    for name, color in colors.items():
        require(name.strip() and isinstance(color, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", color),
                f"Invalid Flexoki entry {name!r}")

    rows = (curated / "fluent-emoji/index.tsv").read_text(encoding="utf-8").splitlines()
    require(rows and rows[0] == "folder\tunicode_hex", "Unexpected Fluent Emoji header")
    names, sequences = set(), set()
    for number, row in enumerate(rows[1:], 2):
        name, _, sequence = row.partition("\t")
        error = f"Invalid or duplicate Fluent Emoji entry at line {number}"
        require(name.strip() and name not in names, error)
        require(re.fullmatch(r"[0-9A-F]{4,6}(?: [0-9A-F]{4,6})*", sequence), error)
        points = tuple(int(hex_value, 16) for hex_value in sequence.split())
        require(all(n <= 0x10FFFF and not 0xD800 <= n <= 0xDFFF for n in points), error)
        require(points not in sequences, error)
        names.add(name)
        sequences.add(points)
    require(len(names) == 1595, "Expected 1,595 Fluent Emoji entries")
    return len(colors), len(names)


def check_review(root, files):
    review = read_json(root / "reviewed-sources.json")
    covered, totals = set(), Counter()
    for item in review["snapshots"]:
        require(re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/tree/[a-f0-9]{40}",
                             item["source"]), f"Unpinned source for {item['name']}")
        counts = item["counts"]
        require(counts["regular"] == counts["binary"] + counts["large"] + counts["text"]
                and counts["skills"] == len(item["skill_files"]), f"Scan counts for {item['name']}")
        totals.update(counts)
        covered.add(local_file(root, root, item["guide"]))
        if "data" in item:
            record = item["data"]
            digest = hashlib.sha256(local_file(root, root, record["path"]).read_bytes()).hexdigest()
            require(digest == record["sha256"], f"Changed data for {item['name']}")
    require(dict(totals) == review["totals"], "Review totals do not add up")
    curated = root / "references/curated"
    require(covered == {p for p in files if curated in p.parents and p.name == "guide.md"},
            "Source review and curated guides disagree")
    return len(review["snapshots"])


def check(root):
    files = set()
    for path in root.rglob("*"):
        require(not path.is_symlink(), f"Unexpected symlink {path}")
        if path.is_file():
            files.add(path)
    require([p for p in files if p.name.lower() == "skill.md"] == [root / "SKILL.md"],
            "Expected a single SKILL.md at the skill root")
    colors, emoji = check_curated(root / "references/curated", files)
    guides, links = check_links(root, files)
    sources = check_review(root, files)
    records = read_json(root / "sources.lock.json")
    require(isinstance(records, dict) and records, "Expected a nonempty source lock")
    for name, entry in records.items():
        digest = hashlib.sha256(local_file(root, root, name).read_bytes()).hexdigest()
        require(isinstance(entry, dict) and digest == entry.get("sha256"), f"SHA-256 mismatch for {name}")
    print(f"Verified {guides} guides, {links} local links, {len(records)} source hashes, {sources} reviewed snapshots, "
          f"{colors} colours and {emoji:,} emoji entries in {root}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path, nargs="?", default=DEFAULT)
    try:
        check(parser.parse_args().skill.expanduser().resolve())
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
