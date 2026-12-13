"""Python 3.10+, standard library only."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

def check(ok, field):
    if not ok:
        raise ValueError(field)

def unique(pairs):
    obj = dict(pairs)
    check(len(obj) == len(pairs), "duplicate JSON key")
    return obj

def string(v):
    return isinstance(v, str) and bool(v.strip()) and v == v.strip()

def url(v):
    if not string(v) or any(c.isspace() for c in v):
        return False
    u = urlsplit(v)
    return u.scheme == "https" and u.hostname and u.username is None

def ident(v):
    return string(v) and re.fullmatch("[a-z0-9][a-z0-9-]{0,63}", v)

def fields(v, required, optional=""):
    check(isinstance(v, dict), "expected object")
    missing = set(required.split()) - v.keys()
    extra = v.keys() - set((required+" "+optional).split())
    check(not missing and not extra, f"missing={missing}, unexpected={extra}")

def validate(path, banks, ids, stems):
    check(path.stat().st_size <= 10*1024*1024, "file > 10 MiB")
    b = json.loads(path.read_bytes().decode("utf-8"), object_pairs_hook=unique)
    fields(b, "schemaVersion bankId version title language questions")
    check(type(b["schemaVersion"]) is int and b["schemaVersion"] == 1, "schemaVersion")
    check(type(b["version"]) is int and b["version"] > 0, "version")
    key = b["bankId"]
    check(ident(key) and key not in banks, "invalid or duplicate bankId")
    check(path.name in ("example.json", key+".json"), "filename must match bankId")
    banks.add(key)
    check(string(b["title"]) and b["language"] in ("zh-CN","en"), "title/language")
    check(isinstance(b["questions"], list) and b["questions"], "questions")
    for i,q in enumerate(b["questions"],1):
        try:
            fields(q,"id type difficulty tags question answer keyPoints source","aliases followUps references")
            check(ident(q["id"]) and q["id"] not in ids, "invalid or duplicate id")
            ids.add(q["id"])
            check(q["type"] in "technical coding sql system_design behavioral scenario".split(), "type")
            check(q["difficulty"] in ("easy","medium","hard"), "difficulty")
            check(string(q["question"]) and string(q["answer"]), "question/answer")
            stem = (b["language"], " ".join(q["question"].casefold().split()))
            check(stem not in stems, "duplicate question")
            stems.add(stem)
            for k,low,high in [("tags",1,12),("keyPoints",1,8),("aliases",0,10),("followUps",0,5),("references",0,10)]:
                a = q.get(k,[])
                check(isinstance(a,list) and low <= len(a) <= high and all(map(string,a)) and len(set(a)) == len(a), k)
            check(all(map(url,q.get("references",[]))), "references")
            s = q["source"]
            if s != {"kind":"original"}:
                fields(s,"kind title url license attribution")
                check(s["kind"] == "licensed" and all(map(string,s.values())) and url(s["url"]), "source")
        except ValueError as e:
            raise ValueError(f"question #{i}: {e}") from e
    return len(b["questions"])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python validate.py BANK.json [BANK.json ...]")
    banks, ids, stems = set(), set(), set()
    for name in sys.argv[1:]:
        try:
            print(name, "OK", validate(Path(name), banks, ids, stems))
        except (OSError, ValueError, RecursionError) as e:
            sys.exit(f"{name}: {e}")
