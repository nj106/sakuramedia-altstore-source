#!/usr/bin/env python3
import json, urllib.request, pathlib
root = pathlib.Path(__file__).parent
src = json.loads((root/"source.json").read_text())
req = urllib.request.Request("https://api.github.com/repos/tinypinglite/sakuramedia/releases?per_page=20", headers={"Accept":"application/vnd.github+json","User-Agent":"sakuramedia-altstore-source"})
releases = json.load(urllib.request.urlopen(req))
for r in releases:
    if r["prerelease"]:
        continue
    ipa = next((a for a in r["assets"] if a["name"].endswith(".ipa")), None)
    if not ipa:
        continue
    version = r["tag_name"].lstrip("v")
    app = src["apps"][0]
    entry = {"version":version,"date":r["published_at"],"downloadURL":ipa["browser_download_url"],"size":ipa["size"],"minOSVersion":"15.0"}
    app.update({"version":version,"versionDate":r["published_at"],"downloadURL":ipa["browser_download_url"],"size":ipa["size"]})
    app["versions"] = [entry] + [v for v in app.get("versions",[]) if v["version"] != version]
    break
(root/"source.json").write_text(json.dumps(src,indent=2,ensure_ascii=False)+"\n")
print("stable", src["apps"][0]["version"])
