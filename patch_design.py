import base64, json, os, urllib.request

repo = "your-council/your-council-design"
path = "DESIGN.md"
branch = "main"
token = os.environ["GITHUB_TOKEN"]
headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json", "Content-Type": "application/json"}


def api(method, url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as r:
        raw = r.read()
    return json.loads(raw) if raw else None


base = "https://api.github.com/repos/" + repo
old = "Both site repos are connected to their Spacefast spaces, and the first build from each repo is live at the URLs above. The five hard-coded demo URLs do not change while the sites stay on Spacefast."
new = "Both site repos are connected to their Spacefast spaces, and the first build from each repo is live at the URLs above. **Spacefast builds are started by hand** with the \"Build Now\" button in the space's Builds page. Auto build is off for now. To publish a change: commit and push to `main` in the site repo, open the Spacefast Builds page, then click Build Now. The five hard-coded demo URLs do not change while the sites stay on Spacefast."

cur = api("GET", base + "/contents/" + path + "?ref=" + branch)
text = base64.b64decode(cur["content"]).decode()
if new in text:
    print("already patched")
else:
    assert text.count(old) == 1, "old sentence not found exactly once"
    text = text.replace(old, new)
    msg = "docs: record that Spacefast builds are started by hand\n\n\ud83e\udd16 Generated with Codebuff\n\nCo-Authored-By: Codebuff <noreply@codebuff.com>"
    who = {"name": "John Kelly", "email": "johnkellydesign@gmail.com"}
    api("PUT", base + "/contents/" + path, {"message": msg, "content": base64.b64encode(text.encode()).decode(), "sha": cur["sha"], "branch": branch, "author": who, "committer": who})

for p in [".github/workflows/patch-design.yml", "patch_design.py"]:
    c = api("GET", base + "/contents/" + p + "?ref=" + branch)
    api("DELETE", base + "/contents/" + p, {"message": "chore: remove one-time patch job\n\n\ud83e\udd16 Generated with Codebuff\n\nCo-Authored-By: Codebuff <noreply@codebuff.com>", "sha": c["sha"], "branch": branch})
