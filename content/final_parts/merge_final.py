# 기말 장 퀴즈·낱말 조각(final_parts/*_quiz.json, *_words.json)을 base_data.json·easy_data.json에 합친다 — 다시 돌려도 중복 없음
import glob, json, os, sys

C = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(C, "final_parts")
bp, ep = os.path.join(C, "base_data.json"), os.path.join(C, "easy", "easy_data.json")
base, easy = json.load(open(bp, encoding="utf-8")), json.load(open(ep, encoding="utf-8"))

# 지난번에 합친 기말 문제(ch가 f_로 시작)는 지우고 새로 넣는다
base["quiz"] = [q for q in base["quiz"] if not q["ch"].startswith("f_")]
added_q = 0
for f in sorted(glob.glob(os.path.join(P, "c*_quiz.json"))):
    items = json.load(open(f, encoding="utf-8"))
    bad = [q for q in items if not q.get("ch", "").startswith("f_")]
    if bad:
        sys.exit(f"{os.path.basename(f)}: ch가 f_로 시작하지 않는 문제 {len(bad)}개")
    base["quiz"] += items
    added_q += len(items)

terms = {w["term"] for w in easy["glossary"] if not w.get("final")}
easy["glossary"] = [w for w in easy["glossary"] if not w.get("final")]
added_w = 0
for f in sorted(glob.glob(os.path.join(P, "c*_words.json"))):
    for w in json.load(open(f, encoding="utf-8")):
        if w["term"] in terms:
            continue
        w["final"] = True
        easy["glossary"].append(w)
        terms.add(w["term"])
        added_w += 1

json.dump(base, open(bp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(easy, open(ep, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"기말 문제 {added_q}개, 낱말 {added_w}개 합침 · 전체 문제 {len(base['quiz'])} · 낱말 {len(easy['glossary'])}")
