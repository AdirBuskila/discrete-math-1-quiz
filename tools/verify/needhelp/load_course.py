"""Shared loader for the needhelp check scripts: returns {question id: question} of one course."""
import json, os, subprocess

JS = r"""
const fs=require('fs'),path=require('path');const dir=process.argv[1];const out={};
for(const f of fs.readdirSync(dir).filter(f=>/^C\d+\.js$/.test(f)).sort()){
  new Function('COURSE_LEVEL',fs.readFileSync(path.join(dir,f),'utf8'))((id,lv)=>{out[lv.id]=lv;});}
process.stdout.write(JSON.stringify(out));
"""


def load(course):
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "courses", course)
    levels = json.loads(subprocess.check_output(["node", "-e", JS, os.path.abspath(d)]))
    return {q["id"]: q for lv in levels.values() for q in lv["questions"] if "id" in q}


def checker(Q):
    def mcq(qid, truths):
        q = Q[qid]
        ids = [o["id"] for o in q["options"]]
        assert len(truths) == len(ids), qid
        assert sum(map(bool, truths)) == 1, f"{qid}: {truths}"
        assert ids[[bool(t) for t in truths].index(True)] == q["correctId"], f"{qid}: key mismatch"

    def num(qid, v):
        s = Q[qid]["step"]
        assert s["type"] == "numeric" and s["answer"] == v, f"{qid}: stored {s['answer']} vs {v}"
    return mcq, num
