"""Load profile data: GitHub GraphQL when a token is set, fallback.json otherwise."""
import base64
import json
import os
import pathlib
import urllib.request
from collections import Counter
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).parent
LOGIN = os.environ.get("PROFILE_LOGIN", "maleyalui")

REPO = ("name description stargazerCount pushedAt "
        "languages(first:5,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}")
QUERY = """query($login:String!){user(login:$login){
 login name bio avatarUrl followers{totalCount}
 repos:repositories(ownerAffiliation:OWNER,privacy:PUBLIC,first:100,orderBy:{field:PUSHED_AT,direction:DESC}){
   totalCount nodes{...R}}
 pinnedItems(first:6,types:REPOSITORY){nodes{...R}}
 contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount weekday}}}}}}
fragment R on Repository{%s}""" % REPO


def _gql(token):
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", body, {
        "Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-cards"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["data"]["user"]


def _avatar(url):
    with urllib.request.urlopen(url + ("&" if "?" in url else "?") + "s=200", timeout=30) as r:
        mime = r.headers.get("Content-Type", "image/png")
        return f"data:{mime};base64,{base64.b64encode(r.read()).decode()}"


def _langs(repo):
    edges = repo["languages"]["edges"]
    total = sum(e["size"] for e in edges) or 1
    return [[e["node"]["name"], e["node"]["color"], round(100 * e["size"] / total)] for e in edges]


def _shape(u):
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"]
    cal = [[0] * 7 for _ in weeks]
    for i, wk in enumerate(weeks):
        for day in wk["contributionDays"]:
            cal[i][day["weekday"]] = day["contributionCount"]
    repos = u["repos"]["nodes"]
    size = Counter()
    for r in repos:
        for e in r["languages"]["edges"]:
            size[e["node"]["name"]] += e["size"]
    picks = u["pinnedItems"]["nodes"] or [r for r in repos if r["name"] != LOGIN][:4]
    out = {"login": u["login"], "name": u["name"], "bio": u["bio"] or "", "calendar": cal,
           "followers": u["followers"]["totalCount"], "repos": u["repos"]["totalCount"],
           "stars": sum(r["stargazerCount"] for r in repos),
           "langs": [n for n, _ in size.most_common(4)],
           "projects": [{"name": r["name"], "desc": r["description"] or "", "stars": r["stargazerCount"],
                         "pushed": r["pushedAt"], "langs": _langs(r)} for r in picks]}
    try:
        out["avatar"] = _avatar(u["avatarUrl"])
    except Exception as e:  # initials fallback is fine
        print("avatar skipped:", e)
    return out


def ago(iso):
    days = (datetime.now(timezone.utc) - datetime.fromisoformat(iso.replace("Z", "+00:00"))).days
    if days < 1:
        return "today"
    return f"{days}d ago" if days < 30 else f"{days // 30}mo ago" if days < 365 else f"{days // 365}y ago"


def load():
    data = json.loads((HERE / "fallback.json").read_text())
    data["login"], data["source"] = LOGIN, "fallback"
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        try:
            data.update(_shape(_gql(token)))
            data["source"] = "github"
        except Exception as e:
            print("live fetch failed, using fallback data:", e)
    days = [n for wk in data["calendar"] for n in wk]
    data["stats"] = {"total": sum(days), "active": sum(1 for n in days if n), "busiest": max(days),
                     "stars": data["stars"], "repos": data["repos"], "followers": data["followers"]}
    for p in data["projects"]:
        p["updated"] = ago(p["pushed"])
    return data
