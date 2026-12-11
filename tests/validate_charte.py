"""Validate the local draft payload, not its semantic truth or approval."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "derived/proposals/charte-universelle-v0.1.json"
ADMITTED = ROOT / "canon/domain/referentiel-thematique.json"

def validate(doc):
    assert doc["format"] == "koa-charter-draft/0.1"
    assert doc["version"] == "0.1.0"
    assert doc["status"] == "candidate_for_review"
    dims = doc["dimensions"]
    domains = doc["domains"]
    assert [d["id"] for d in dims] == [f"D{i:02d}" for i in range(1, 5)]
    assert [d["id"] for d in domains] == [f"T{i:02d}" for i in range(1, 17)]
    ids = {d["id"] for d in dims}
    for d in dims:
        assert d["labels"]["fr"].strip()
    themes = 0
    for i, d in enumerate(domains):
        assert d["dimension_id"] == f"D{i//4+1:02d}"
        assert d["id"] not in ids
        ids.add(d["id"])
        assert d["labels"]["fr"].strip() and d["definitions"]["fr"].strip()
        assert [t["id"] for t in d["themes"]] == [f"{d['id']}.{j:02d}" for j in range(1, 9)]
        for t in d["themes"]:
            assert t["id"] not in ids
            ids.add(t["id"])
            assert t["labels"]["fr"].strip() and t["definitions"]["fr"].strip()
            themes += 1
    assert themes == 128 and len(ids) == 148
    assert "context_scope" in doc["conditional_fields"]
    assert "theme_id" in doc["annotation_minimum"]
    assert "charter_version" in doc["annotation_minimum"]
    return len(ids)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--admitted", action="store_true", help="Also verify copied pilot payload matches draft")
    args = parser.parse_args()
    count = validate(json.loads(DRAFT.read_text(encoding="utf-8")))
    if args.admitted:
        assert ADMITTED.read_bytes() == DRAFT.read_bytes(), "Copied pilot differs from reviewed draft"
    print(f"OK: {count} unique local identifiers; 4 dimensions, 16 domains, 128 themes. Structural check only.")
