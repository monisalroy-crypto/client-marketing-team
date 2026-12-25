#!/usr/bin/env python3
"""Build the downloadable files in dist/ from the client-marketing-team/ folder.

Usage:
  python scripts/build.py          rebuild dist/
  python scripts/build.py --check  fail if dist/ is out of date (used by CI)
"""
import io, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "client-marketing-team")
DIST = os.path.join(ROOT, "dist")
SELF_CHECK = os.path.join(ROOT, "portable", "pre-send-self-check.md")
REF_ORDER = ["playbooks", "idea-library", "advanced-growth", "brand-and-competition",
             "search-marketing", "international-and-inclusive", "client-operations",
             "growth-channels", "pricing-planning-and-reviews", "proof-replies-and-moments",
             "video-creators-and-tracking", "partners-loyalty-events-and-press", "sensitive-products-and-audiences", "examples", "prompt-list"]


def build_skill_zip():
    """Zip the skill folder byte-for-byte reproducibly (sorted, fixed dates)."""
    buf = io.BytesIO()
    files = []
    for dirpath, _, names in os.walk(SKILL):
        for n in names:
            full = os.path.join(dirpath, n)
            files.append(os.path.relpath(full, ROOT).replace(os.sep, "/"))
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in sorted(files):
            info = zipfile.ZipInfo(rel, date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            with open(os.path.join(ROOT, rel), "rb") as f:
                z.writestr(info, f.read())
    return buf.getvalue()


def build_all_in_one():
    """Combine SKILL.md, every reference file and the self-check into one Markdown file."""
    refs_dir = os.path.join(SKILL, "references")
    found = sorted(f[:-3] for f in os.listdir(refs_dir) if f.endswith(".md"))
    missing = sorted(set(found) - set(REF_ORDER))
    if missing:
        sys.exit(f"Add these reference files to REF_ORDER in scripts/build.py: {missing}")
    with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as f:
        skill = re.sub(r"^---\n.*?\n---\n", "", f.read(), flags=re.S)
    version = re.search(r"^Skill version .*$", skill, flags=re.M)
    if not version:
        sys.exit("SKILL.md has no 'Skill version' line.")
    out = ["# Client Marketing Team (all-in-one)\n",
           f"**{version.group(0)}**\n\n",
           "Use this whole file as the instructions or knowledge file for any AI assistant. "
           "Wherever the instructions say to read `references/<name>.md`, use the section of this "
           "file with that name below. Ignore any mention of `tests/qa-test-suite.md`; it is not included.\n\n---\n\n",
           skill.strip(), "\n"]
    for name in REF_ORDER:
        if name not in found:
            continue
        with open(os.path.join(refs_dir, name + ".md"), encoding="utf-8") as f:
            out.append(f"\n\n---\n\n# references/{name}.md\n\n{f.read().strip()}\n")
    # Last on purpose: assistants follow the end of a long file most closely.
    with open(SELF_CHECK, encoding="utf-8") as f:
        out.append(f"\n\n---\n\n{f.read().strip()}\n")
    return "".join(out).encode("utf-8")


def zip_contents(source):
    """Map each file name in a zip to its uncompressed bytes."""
    with zipfile.ZipFile(source) as z:
        return {n: z.read(n) for n in z.namelist()}


def same(path, data):
    """Compare by content: zip compression bytes differ between zlib versions."""
    with open(path, "rb") as f:
        old = f.read()
    if path.endswith(".skill"):
        try:
            return zip_contents(io.BytesIO(old)) == zip_contents(io.BytesIO(data))
        except zipfile.BadZipFile:
            return False
    return old == data


def main():
    targets = {
        "client-marketing-team.skill": build_skill_zip(),
        "client-marketing-team-all-in-one.md": build_all_in_one(),
    }
    check = "--check" in sys.argv
    stale = []
    for name, data in targets.items():
        path = os.path.join(DIST, name)
        if check:
            if not os.path.exists(path) or not same(path, data):
                stale.append(name)
        else:
            os.makedirs(DIST, exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            print(f"built dist/{name}")
    if check:
        if stale:
            print("Out of date: " + ", ".join("dist/" + s for s in stale))
            print("Run: python scripts/build.py, then commit the dist/ folder.")
            sys.exit(1)
        print("dist/ is up to date.")


if __name__ == "__main__":
    main()
