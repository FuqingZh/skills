"""Recount the archived observations, without invoking a model or the network."""

import csv
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent


def read(path):
    return (BASE / path).read_text(encoding="utf-8")


def load(path):
    return json.loads(read(path))


def compact(text):
    return "".join(text.split())


def routing():
    runs = load("Routing09/runs.json")
    scores = load("Routing09/scores.json")
    assert len(runs) == 40 and runs.keys() == scores.keys()
    for condition, expected in {"x": (16, 10, 1, 4, 16), "y": (16, 0, 0, 0, 16), "z": (8, 2, 0, 1, 0)}.items():
        hits = [run["hits"] for key, run in runs.items() if key.endswith(condition)]
        counts = (len(hits), sum(h["D"] == "full" for h in hits),
                  sum(h["D"].startswith("partial") for h in hits),
                  sum(h["A"] == "full" for h in hits), sum(h["P"] == "full" for h in hits))
        assert counts == expected, counts
    for key, run in runs.items():
        page = read(f"Routing09/{key[0]}.md")
        block = page.split("## " + run["ref"] + " ", 1)[1]
        block = re.split(r"(?m)^## [A-H]\d ", block)[0]
        assert compact(run["text"]) in compact(block), key
        assert len(compact(run["text"])) == run["length"]
        assert len(scores[key]) == 2
        for fields, reason in scores[key]:
            assert "".join(map(str, fields)) + compact(reason) in compact(block), key
    pairs = [k[:-1] for k in runs if k.endswith("x") and runs[k]["hits"]["D"] == "full"]
    for c, expected in [("x", [20, 20, 19]), ("y", [20, 20, 20])]:
        totals = [sum(score[i] for k in pairs for score, _ in scores[k + c]) / 2 for i in range(3)]
        assert totals == expected, totals
    print("Routing: 40 answers, 80 ratings, 10 full-read pairs.")


def regression():
    rows = list(csv.DictReader(read("Regression08/ratings.csv").splitlines()))
    assert len(rows) == len({(r["arm"], r["task"]) for r in rows}) == 240
    mapping = load("Regression08/key.json")
    prior = load("Regression07/key.json")
    for r in rows:
        t = r["task"]
        assert mapping[t][r["id"]] == r["arm"]
        page = read(f"Regression08/{t}.md")
        section = page.split("\u3000" + r["id"] + " ", 1)[1].split("\n## 6.")[0]
        text = section.split("\n", 1)[1].split("**本轮**")[0]
        assert len(compact(text)) == int(r["length"]), r["id"]
        if r["arm"][0] == "3":
            assert prior[t][r["old_id"]] == r["arm"][1]
        for prefix, marker in [("", "**本轮**"), ("old_", "**上轮**")]:
            if not r[prefix + "id"]:
                continue
            rating = section.split(marker)[1].split("**上轮**")[0]
            actual = re.findall(r"(?m)^([01] [01] [012] [012])　", rating)
            expected = [" ".join(r[prefix + field + i] for field in "fcwr") for i in "12"]
            assert actual == expected, (r["id"], actual, expected)
    for version, prefix, expected in [("2", "", [1, 2, 1, 0, 0]), ("3", "", [3, 2, 2, 0, 3]),
                                       ("3", "old_", [3, 2, 2, 1, 3])]:
        groups = []
        for arms in ["bj", "di", "ah", "cf", "eg"]:
            group = [r for r in rows if r["arm"][0] == version and r["arm"][1] in arms]
            assert len(group) == 24
            assert all(r[prefix+"c1"] == r[prefix+"c2"] == "1" for r in group if r["task"] in "EGKL")
            groups.append(sum(r[prefix+"f1"] == r[prefix+"f2"] == "1" for r in group if r["task"] in "ABCDFHIJ"))
        assert groups == expected, groups
    lengths = {(r["arm"], r["task"]): int(r["length"]) for r in rows}
    for model, expected in [("2", (19, 10.7)), ("3", (18, 9.4))]:
        pairs = [(lengths[model + a, t], lengths[model + b, t]) for a, b in ["ba", "jh"] for t in "ABCDEFGHIJKL"]
        result = (sum(a > b for a, b in pairs), round(100 * (1 - sum(b for a, b in pairs) / sum(a for a, b in pairs)), 1))
        assert result == expected, result
    print("Replay: 240 answers, 480 mixed ratings, 240 earlier ratings, paired lengths.")


def articles():
    for name, count in [("", 6), ("等篇幅消融", 12), ("一句话对照", 8)]:
        root = Path("Memex编辑判断实验") / name
        ids = re.findall(r"第\d轮 \S+ (.) ", read(root / "设计/分组.md"))
        assert len(set(ids)) == count
        for tag in ids:
            paper = read(root / ("答卷" if name else "匿名卷") / (tag + ".md"))
            parts = re.split(r"(?m)^#+\s*稿件\s*([桐松杉竹]).*$", paper)
            assert len(parts) == 9
            for t, body in zip(parts[1::2], parts[2::2]):
                assert body.strip() in read(root / ("对照" + t + ".md"))
    print("Article editing: 26 submissions, 104 reviews.")


def selection():
    for folder, count in [("选题与否题实测", 80), ("选题双因素消融", 92)]:
        addresses = re.findall(r"\]\((https://www.info.gov.hk/[^)]+)\)\|[a-f0-9]{64}\|", read(folder + "/公报.md"))
        assert len(set(addresses)) == count
        assert len(list((BASE / folder).glob("[0-9][0-9].md"))) == 12
    for n in [17, 36, 58, 64, 83, 91]:
        for stage in ["初", "变", "稿"]:
            assert read(f"开放选题探索盲测/{n}{stage}.md").strip()
        assert load(f"开放选题探索盲测/{n}网.json")
    for judge in "甲乙":
        table = read(f"选题双因素消融/盲评{judge}.md")
        marks = {}
        for line in table.splitlines():
            if re.match(r"\| \d", line):
                key, *bits = map(int, line.strip("|").split("|"))
                marks[key] = bits
        assert len(marks) == 12
        neither, combine, withdraw, both = [72, 19], [24, 86], [63, 35], [48, 57]
        assert [sum(sum(marks[i][:2]) for i in ids)
                for ids in (neither + withdraw, combine + both)] == [4, 5]
        assert [sum(marks[i][-1] for i in ids)
                for ids in (neither + combine, withdraw + both)] == [2, 4]
    formats = {}
    for n in [47, 61, 25, 83, 76, 39, 58, 14, 92, 32]:
        assert read(f"已有材料否题盲测/任务{n}.md")
        decisions = re.findall(r"(?m)^\s*(\d+)\s*[|｜]\s*([文讯撤])", read(f"已有材料否题盲测/{n}.md"))
        assert len(decisions) == 12, n
        formats[n] = {int(k): v for k, v in decisions}
        assert set(formats[n]) == set(range(1, 13))
    expected = dict(enumerate("讯文讯文撤文文讯文讯撤文", 1))
    for left, right in [(25, 76), (83, 39), (58, 92), (14, 32)]:
        assert formats[left] == formats[right]
    assert all(formats[n] == expected for n in [47, 61, 25, 83, 92])
    assert formats[32] == {**expected, 12: "讯"}
    print("Selection: 172 sources, 24 initial/factorial submissions, 120 format decisions, 6 search runs.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all checks are enabled.")
    routing()
    regression()
    articles()
    selection()
