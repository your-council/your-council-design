import base64, json, os, traceback, urllib.request

repo = "your-council/your-council-design"
branch = "main"
token = os.environ["GITHUB_TOKEN"]
headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json", "Content-Type": "application/json"}
base = "https://api.github.com/repos/" + repo


def api(method, url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


def put(path, text, msg, sha=None):
    body = {"message": msg, "content": base64.b64encode(text.encode()).decode(), "branch": branch}
    if sha:
        body["sha"] = sha
    return api("PUT", base + "/contents/" + path, body)


log = []
old = "Both site repos are connected to their Spacefast spaces, and the first build from each repo is live at the URLs above. The five hard-coded demo URLs do not change while the sites stay on Spacefast."
new = "Both site repos are connected to their Spacefast spaces, and the first build from each repo is live at the URLs above. **Spacefast builds are started by hand** with the \"Build Now\" button in the space's Builds page. Auto build is off for now. To publish a change: commit and push to `main` in the site repo, open the Spacefast Builds page, then click Build Now. The five hard-coded demo URLs do not change while the sites stay on Spacefast."
try:
    cur = api("GET", base + "/contents/DESIGN.md?ref=" + branch)
    text = base64.b64decode(cur["content"]).decode()
    if new in text:
        log.append("already patched")
    elif text.count(old) != 1:
        log.append("old sentence count = %d" % text.count(old))
    else:
        put("DESIGN.md", text.replace(old, new), "docs: record that Spacefast builds are started by hand\n\n🤖 Generated with Codebuff\n\nCo-Authored-By: Codebuff <noreply@codebuff.com>", cur["sha"])
        log.append("DESIGN.md patched")
except Exception:
    log.append(traceback.format_exc())
try:
    res = api("GET", base + "/contents/patch_design.py?ref=" + branch)
    put("patch-result.txt", "\n".join(log) + "\n", "chore: write patch result\n\n🤖 Generated with Codebuff\n\nCo-Authored-By: Codebuff <noreply@codebuff.com>", res.get("sha"))
except Exception:
    pass
