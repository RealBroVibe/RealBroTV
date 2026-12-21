import json
import re
import sys
from pathlib import Path

tag = sys.argv[1]
data = Path("badging.txt").read_text()
package, code, name = re.search(
    r"^package: name='([^']+)' versionCode='(\d+)' versionName='([^']+)'", data, re.M
).groups()
minimum = int(re.search(r"^sdkVersion:'(\d+)'", data, re.M)[1])
if package != "com.realbrovibe.realbrotv" or tag != "v" + name or "application-label:'RealBroTV'" not in data:
    raise ValueError("Unexpected APK identity")
previous = Path("previous.json")
history = []
if previous.exists():
    old = json.loads(previous.read_text())
    if int(code) <= old["channels"][0]["latestVersionCode"]:
        raise ValueError("Release must increment versionCode")
    history = old["changelog"]
channel = dict(name="release", latestVersionCode=int(code), latestVersionName=tag,
               minAPI=minimum, url=f"https://github.com/RealBroVibe/RealBroTV/releases/download/{tag}/RealBroTV.apk")
history.insert(0, dict(versionCode=int(code), versionName=tag, changes=f"RealBroTV на базе TV Bro {tag}"))
Path("latest_version.json").write_text(json.dumps(dict(channels=[channel], changelog=history),
                                                  ensure_ascii=False, indent=2) + "\n")
