"""Parse content/*.txt into src/data/bank.json for the Next.js site.

Run:  python3 scripts/export.py
Each question block starts with "@Q <tf|mcq> <marks> [fig=name] [t=week] [keep]".
Option order is shuffled with a fixed seed so answers are spread evenly over A-D.
"""
import json, os, random, re, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from figdefs import FIGS  # noqa: E402

FILES = ["w01.txt", "w02.txt", "w03.txt", "w04.txt", "w05.txt", "w07.txt", "w08.txt",
         "w09.txt", "w10.txt", "w11.txt", "mock.txt"]
TAGS = r"WEEK|KEY|READ|INTRO|Q|A|B|C|D|E|ANS|EXP|WRONG|LINK"


def parse(path):
    text = open(os.path.join(ROOT, "content", path), encoding="utf-8").read()
    sec = {"keys": [], "reads": [], "qs": [], "intro": ""}
    cur = None
    tag = None
    for raw in text.split("\n"):
        line = raw.rstrip()
        m = re.match(rf"^@({TAGS})\b ?(.*)$", line)
        if m:
            tag, val = m.group(1), m.group(2)
            if tag == "WEEK":
                p = [s.strip() for s in val.split("|")]
                sec.update(id=p[0], title=p[1], sub=p[2] if len(p) > 2 else "")
            elif tag == "INTRO":
                sec["intro"] = val
            elif tag == "KEY":
                sec["keys"].append(val)
            elif tag == "READ":
                t, u = [s.strip() for s in val.split("|", 1)]
                sec["reads"].append({"t": t, "u": u})
            elif tag == "Q":
                p = val.split()
                q = {"type": p[0], "marks": int(p[1]), "fig": None, "topic": None, "text": "", "opts": {},
                     "ans": None, "exp": "", "wrong": [], "links": [], "keep": "keep" in p[2:]}
                for extra in p[2:]:
                    if extra.startswith("fig="):
                        q["fig"] = extra[4:]
                    if extra.startswith("t="):
                        q["topic"] = extra[2:]
                sec["qs"].append(q)
                cur = q
            elif tag in "ABCDE":
                cur["opts"][tag] = val
            elif tag == "ANS":
                cur["ans"] = val.strip()
            elif tag == "EXP":
                cur["exp"] = val
            elif tag == "WRONG":
                k, v = val.split("|", 1)
                cur["wrong"].append([k.strip(), v.strip()])
            elif tag == "LINK":
                t, u = [s.strip() for s in val.split("|", 1)]
                cur["links"].append({"t": t, "u": u})
            continue
        if tag is None:
            continue
        if tag == "Q" and cur is not None:
            cur["text"] += ("\n" if cur["text"] else "") + line
        elif tag in "ABCDE" and cur is not None:
            cur["opts"][tag] += "\n" + line
        elif tag == "EXP":
            cur["exp"] += "\n" + line
        elif tag == "WRONG":
            cur["wrong"][-1][1] += "\n" + line
        elif tag == "INTRO":
            sec["intro"] += "\n" + line
        elif tag == "KEY":
            sec["keys"][-1] += " " + line.strip()
    shuffle(sec)
    return sec


def shuffle(sec):
    mcqs = [q for q in sec["qs"] if q["type"] == "mcq" and not q["keep"] and q["ans"] in q["opts"]]
    rnd = random.Random(zlib.crc32(sec["id"].encode()))
    targets = (list("ABCD") * (len(mcqs) // 4 + 1))[:len(mcqs)]
    rnd.shuffle(targets)
    for q, tgt in zip(mcqs, targets):
        keys = list(q["opts"])
        if tgt not in keys:
            tgt = keys[-1]
        others = [k for k in keys if k != q["ans"]]
        random.Random(zlib.crc32(q["text"].encode())).shuffle(others)
        perm = [q["ans"] if k == tgt else others.pop(0) for k in keys]
        newopts = {keys[i]: q["opts"][perm[i]] for i in range(len(keys))}
        old2new = {perm[i]: keys[i] for i in range(len(keys))}
        q["ans"] = old2new[q["ans"]]
        q["wrong"] = sorted([[old2new.get(k, k), v] for k, v in q["wrong"]])
        q["opts"] = newopts


def para(s):
    s = s.strip()
    if not s:
        return ""
    out = []
    for b in re.split(r"\n\s*\n", s):
        b = b.strip()
        if re.match(r"^<(pre|table|div|ul|ol)", b):
            out.append(b)
        else:
            out.append("<p>" + b.replace("\n", "<br>") + "</p>")
    return "".join(out)


def check(sec):
    errs = []
    for i, q in enumerate(sec["qs"], 1):
        w = f'{sec["id"]} Q{i}'
        if q["type"] == "tf":
            if q["ans"] not in ("True", "False"):
                errs.append(f"{w}: tf answer {q['ans']!r}")
        else:
            if q["ans"] not in q["opts"]:
                errs.append(f"{w}: answer {q['ans']!r} not in options")
            if len(q["opts"]) < 3:
                errs.append(f"{w}: fewer than 3 options")
            missing = set(q["opts"]) - {q["ans"]} - {k for k, _ in q["wrong"]}
            if missing:
                errs.append(f"{w}: no WRONG note for {sorted(missing)}")
            if len(set(q["opts"].values())) != len(q["opts"]):
                errs.append(f"{w}: duplicate option text")
        if q["fig"] and q["fig"] not in FIGS:
            errs.append(f"{w}: unknown figure {q['fig']}")
        if not q["exp"].strip():
            errs.append(f"{w}: no explanation")
        if sec["id"] == "mock" and not q["topic"]:
            errs.append(f"{w}: mock question missing t=")
    return errs


def to_json(sec):
    qs = []
    for i, q in enumerate(sec["qs"], 1):
        if q["type"] == "tf":
            opts = [{"k": "A", "html": "True"}, {"k": "B", "html": "False"}]
            ans = "A" if q["ans"] == "True" else "B"
        else:
            opts = [{"k": k, "html": v} for k, v in q["opts"].items()]
            ans = q["ans"]
        qs.append({
            "id": f'{sec["id"]}-{i}', "n": i, "type": q["type"], "marks": q["marks"], "topic": q["topic"],
            "text": para(q["text"]), "fig": q["fig"], "options": opts, "answer": ans,
            "exp": para(q["exp"]), "wrong": [{"k": k, "html": v} for k, v in q["wrong"]], "links": q["links"],
        })
    return {"id": sec["id"], "title": sec["title"], "sub": sec["sub"], "intro": para(sec["intro"]),
            "keys": sec["keys"], "reads": sec["reads"], "questions": qs}


def main():
    secs = [parse(f) for f in FILES]
    errs = [e for s in secs for e in check(s)]
    # mock questions must not repeat a weekly question word for word
    weekly = {re.sub(r"\W+", " ", q["text"]).strip().lower() for s in secs if s["id"] != "mock" for q in s["qs"]}
    for s in secs:
        if s["id"] == "mock":
            for i, q in enumerate(s["qs"], 1):
                if re.sub(r"\W+", " ", q["text"]).strip().lower() in weekly:
                    errs.append(f"mock Q{i}: same text as a weekly question")
    for e in errs:
        print("ERROR", e)
    used = {q["fig"] for s in secs for q in s["qs"] if q["fig"]}
    data = {"sections": [to_json(s) for s in secs], "figures": {k: v for k, v in FIGS.items() if k in used}}
    out = os.path.join(ROOT, "src", "data", "bank.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    for s in secs:
        dist = {}
        for q in s["qs"]:
            dist[q["ans"]] = dist.get(q["ans"], 0) + 1
        print(f'{s["id"]:5} {len(s["qs"]):3} questions {sum(q["marks"] for q in s["qs"]):4} marks  answers {dict(sorted(dist.items()))}')
    print("total", sum(len(s["qs"]) for s in secs), "->", out, os.path.getsize(out) // 1024, "KB")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
