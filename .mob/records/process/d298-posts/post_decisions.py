"""Post adopted Avowry decisions to the Decisions category of GitHub Discussions (Decider D298).

Usage: python post_decisions.py --from 257 --to 301 [--apply]
Dry run (default) writes each title and body to <scratch>/posts/DNNN.md for review.
--apply creates one discussion a minute, oldest first, backing off on a rate limit,
and appends "DNNN<TAB>number<TAB>url" to <scratch>/posted.tsv (the facilitator commits the links).
"""
import argparse, glob, json, os, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(os.path.expanduser("~/projects/phrase-lang"))
sys.path.insert(0, str(ROOT / "scripts"))
import decision_files as dfiles  # noqa: E402

SCRATCH = Path(os.environ["TEMP"]) / "avowry-fac"
REPO_ID = "R_kgDOVSbx0g"
CATEGORY_ID = "DIC_kwDOVSbx0s4DMIdR"  # Decisions (maintainer-only)
ACCOUNT = os.path.basename(os.path.expanduser("~"))
# names written as "the product owner", kept outside the repository, one per line
OWNER_NAMES = [l.strip() for l in (SCRATCH / "owner-names.txt").read_text(encoding="utf-8").splitlines() if l.strip()] if (SCRATCH / "owner-names.txt").exists() else []
LABELS = [("decided", "What is being decided"), ("why", "Why it matters"), ("changes", "What changes if adopted"),
          ("options", "Options considered"), ("outcome", "Outcome"), ("owner", "Anything for the product owner")]


def scrub(text):
    text = re.sub(r"[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s]+", "~", text)
    text = text.replace(ACCOUNT, "<user>")
    for name in OWNER_NAMES:
        text = re.sub(r"%s" % re.escape(name), "the product owner", text)
    text = re.sub(r"(?<![\w`])@(\w)", r"`@`\1", text)
    # commit hashes as code so GitHub cannot link an unpushed commit; skip text already inside backticks
    parts = re.split(r"(`[^`\n]*`)", text)
    for i, part in enumerate(parts):
        if not part.startswith("`"):
            parts[i] = re.sub(r"(?<![\w/#.-])([0-9a-f]{7,40})(?![\w/-])",
                              lambda m: f"`{m.group(1)}`" if re.search(r"[a-f]", m.group(1)) and re.search(r"\d", m.group(1)) else m.group(1), part)
    return "".join(parts)


def votes_table(dnum):
    hits = glob.glob(str(ROOT / (".mob/records/**/d%d-ballots/decider-result.json" % dnum)), recursive=True)
    if hits:
        r = json.loads(Path(hits[0]).read_text(encoding="utf-8"))
        counted = set(r.get("counted_seats") or [])
        rows = ["| Role | Seat | Vote | Counted |", "|---|---|---|---|"]
        for role, v in (r.get("votes") or {}).items():
            rows.append(f"| {role} | {v.get('model','')} | {v.get('vote','')} | {'yes' if role in counted else 'no'} |")
        c = (r.get("tally") or {}).get("counts") or {}
        rows.append("")
        rows.append(f"Result: {r.get('result')}; counted votes: " + (", ".join(f"{n} {k}" for k, n in c.items()) or "none") + ".")
        return "\n".join(rows), Path(hits[0]).relative_to(ROOT).as_posix()
    old = ROOT / f".mob/records/deciders/D{dnum}-votes.json"
    if old.exists():
        return "The votes are in the decision record above and in the mob's vote file.", old.relative_to(ROOT).as_posix()
    return "The vote summary is in the decision record above.", None


def build(dnum, meta, records, summaries):
    did = f"D{dnum}"
    item = meta[did]
    title = f"Decider {did}: {item['title']} (ADOPTED)"
    s = summaries.get(did, {})
    plain = "\n\n".join(f"**{label}:** {s[key]}" for key, label in LABELS if s.get(key))
    record = records[did].strip()
    record = re.sub(r"^#### ", "### ", record, flags=re.M)
    table, source = votes_table(dnum)
    src = f" ({source})" if source else ""
    body = (
        "## In plain words\n\n" + (plain or "_A plain-words summary is in the record below._") +
        "\n\n---\n\n## Full record (for the team's checks)\n\n"
        f"This thread records one Decider of the Avowry mob. The git records stay the evidence the mob's checks read "
        f"(docs/decisions/{item['area']}.md{src}); this thread is the place to read and discuss it. Commit ids are shown as text only: "
        "the commits are local until the push hold is lifted.\n\n"
        "## The decision record\n\n" + record +
        "\n\n## Votes\n\n" + table +
        "\n\n## Objections\n\nObjections are welcome in this thread. An objection that names one condition becomes a Decider proposal; "
        "mob seats may comment here too.\n"
    )
    return scrub(title), scrub(body)


def gh_post(title, body):
    q = ("mutation($r:ID!,$c:ID!,$t:String!,$b:String!){createDiscussion(input:{repositoryId:$r,categoryId:$c,title:$t,body:$b})"
         "{discussion{number url}}}")
    for attempt in range(8):
        p = subprocess.run(["gh", "api", "graphql", "-f", "query=" + q, "-f", f"r={REPO_ID}", "-f", f"c={CATEGORY_ID}",
                            "-f", f"t={title}", "-F", "b=@-"], input=body, capture_output=True, text=True, encoding="utf-8")
        if p.returncode == 0:
            d = json.loads(p.stdout)["data"]["createDiscussion"]["discussion"]
            return d["number"], d["url"]
        if "rate limit" in (p.stderr or "").lower():
            time.sleep(120)
            continue
        raise RuntimeError(p.stderr.strip()[:400])
    raise RuntimeError("rate limited 8 times")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="lo", type=int, required=True)
    ap.add_argument("--to", dest="hi", type=int, required=True)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    meta = json.loads((ROOT / "docs/decisions/areas.json").read_text(encoding="utf-8"))
    records, _ = dfiles.records_from_areas(ROOT / "docs/decisions")
    summaries = json.loads((ROOT / ".mob/records/discussion-summaries.json").read_text(encoding="utf-8"))
    posted = SCRATCH / "posted.tsv"
    done = {l.split("\t")[0] for l in posted.read_text(encoding="utf-8").splitlines()} if posted.exists() else set()
    out = SCRATCH / "posts"
    out.mkdir(exist_ok=True)
    for n in range(a.lo, a.hi + 1):
        did = f"D{n}"
        if meta.get(did, {}).get("status") != "adopted" or did not in records:
            continue
        title, body = build(n, meta, records, summaries)
        (out / f"{did}.md").write_text(title + "\n\n" + body, encoding="utf-8")
        if not a.apply or did in done:
            continue
        number, url = gh_post(title, body)
        with posted.open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"{did}\t{number}\t{url}\n")
        print(f"{did} -> #{number}", flush=True)
        time.sleep(60)


if __name__ == "__main__":
    main()
