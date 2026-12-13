"""Combine fresh viewport evidence only after all source-bound assertions pass."""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EVIDENCE = Path(__file__).parent / "evidence"
CURRICULUM = ROOT / "content/curriculum"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def combine():
    manifest = load(CURRICULUM / "manifest.json")
    lessons = {lesson["id"]: lesson for track in manifest["tracks"]
               for module in track["modules"] for lesson in module["lessons"]}
    reports = [(sub, load(EVIDENCE / sub / "results.json"))
               for sub in ["", "desktop-dark", "mobile-light", "mobile-dark"]]
    result = {key: value for key, value in reports[0][1].items() if key != "sessions"}
    result["sessions"] = []
    identities = set()
    for sub, report in reports:
        for key in ["origin", "appRoot", "engineSnapshot", "baseline", "mode", "productionBuildPassed"]:
            assert report[key] == result[key], f"Mixed browser snapshot: {key}"
        assert len(report["sessions"]) == 11, f"Incomplete viewport: {sub}"
        for original in report["sessions"]:
            row = copy.deepcopy(original)
            key = (row["lessonId"], row["viewport"], row["theme"])
            assert key not in identities, f"Duplicate session: {key}"
            identities.add(key)
            assert row["accepted"] is True and not row["consoleErrors"], key
            for check in ["render", "math", "walkthrough", "python", "knowledgeCheck", "layout"]:
                assert row["checks"][check]["status"] == "passed", (key, check)
            assert row["checks"]["experiment"]["status"] in ["passed", "not-applicable"], key
            lesson = lessons[row["lessonId"]]
            assert lesson["status"] == "published", key
            for path, expected in [
                (CURRICULUM / lesson["path"], row["sourceSha256"]),
                (CURRICULUM / "interactions" / (row["lessonId"] + ".json"), row["sidecarSha256"]),
            ]:
                assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, str(path)
            row["screenshots"] = [(Path(sub) / file).as_posix() for file in row["screenshots"]]
            assert row["screenshots"], key
            for file in row["screenshots"]:
                image = (EVIDENCE / file).resolve()
                assert image.is_relative_to(EVIDENCE.resolve()) and image.is_file(), file
            result["sessions"].append(row)
    assert len(identities) == 44
    assert len({key[0] for key in identities}) == 11
    for lesson_id in {key[0] for key in identities}:
        assert {(v, t) for lid, v, t in identities if lid == lesson_id} == {
            ("desktop", "light"), ("desktop", "dark"), ("mobile", "light"), ("mobile", "dark")}
    result["scope"] = "44 scripted production checks across 11 lessons; independent academic approval is separate."
    (EVIDENCE / "combined-results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("44/44 accepted source-bound sessions; 11 lessons, both viewports/themes, zero console errors.")
    return result


if __name__ == "__main__":
    combine()
