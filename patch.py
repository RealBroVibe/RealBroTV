import re
import shutil
import sys
from pathlib import Path

root = Path(sys.argv[1])
app = root / "app"
main = app / "src/main"
res = main / "res"
activity = main / "java/com/phlox/tvwebbrowser/activity/main"
brand = Path(__file__).resolve().parent / "branding"
repo = "https://github.com/RealBroVibe/RealBroTV"
package = "com.realbrovibe.realbrotv"


def replace(path, old, new):
    text = path.read_text()
    if text.count(old) != 1:
        raise ValueError(f"Expected one {old!r} in {path}")
    path.write_text(text.replace(old, new))


gradle = app / "build.gradle.kts"
replace(gradle, 'applicationId = "com.phlox.tvwebbrowser"', f'applicationId = "{package}"')
if 'buildConfigField("Boolean", "BUILT_IN_AUTO_UPDATE", "true")' not in gradle.read_text():
    raise ValueError("Check generic updater configuration")
update = activity / "AutoUpdateModel.kt"
replace(update, "https://raw.githubusercontent.com/truefedex/tv-bro/master/latest_version.json",
        repo + "/releases/latest/download/latest_version.json")
replace(update, "else\n            Calendar.getInstance()\n",
        "else\n            Calendar.getInstance().apply { timeInMillis = 0L }\n")
settings = activity / "SettingsNavigator.kt"
replace(settings, '"https://github.com/truefedex/tv-bro"', f'"{repo}"')
replace(settings, "https://tv-bro-3546c.web.app/msg001.html", "https://github.com/truefedex/tv-bro")
for file in res.glob("values*/*.xml"):
    original = file.read_text()
    text = re.sub(r'(<string name="app_name(?:_short)?"[^>]*>).*?(</string>)',
                  r'\g<1>RealBroTV\2', original, flags=re.S)
    text = text.replace("TV Bro", "RealBroTV").replace("tvbro-bookmarks-", "realbrotv-bookmarks-")
    if text != original:
        file.write_text(text)
if '<string name="app_name">RealBroTV</string>' not in (res/"values/strings.xml").read_text():
    raise ValueError("Check launcher labels")
home = main / "assets/pages/home"
replace(home/"index.html", "TV Bro: Home", "RealBroTV: Home")
shutil.copyfile(brand/"launcher.png", home/"logo.png")
for density in ("mdpi", "hdpi", "xhdpi", "xxhdpi", "xxxhdpi"):
    for name in ("banner", "ic_launcher"):
        (res/f"mipmap-{density}/{name}.webp").unlink()
icons = res/"mipmap-xxxhdpi"
shutil.copyfile(brand/"launcher.png", icons/"ic_launcher.png")
shutil.copyfile(brand/"banner.png", icons/"banner.png")
(res/"drawable/ic_launcher_foreground.xml").unlink()
folder = res/"drawable-xxxhdpi"
folder.mkdir(exist_ok=True)
shutil.copyfile(brand/"foreground.png", folder/"ic_launcher_foreground.png")
replace(res/"values/ic_launcher_background.xml", "#5FACFF", "#68C9FF")
config = app/"common/src/main/java/com/phlox/tvwebbrowser/Config.kt"
replace(config, "prefs.getBoolean(AUTO_CHECK_UPDATES_KEY, Utils.isInstalledByAPK(AppContext.get()))",
        "prefs.getBoolean(AUTO_CHECK_UPDATES_KEY, true)")
replace(settings, "string(R.string.why_icon_changed), URL_WHY_ICON",
        '"Based on TV Bro · github.com/truefedex/tv-bro", URL_WHY_ICON')
replace(settings, "https://raw.githubusercontent.com/truefedex/tv-bro/refs/heads/master/LICENSE.md",
        repo + "/blob/main/LICENSE.md")
(root/"gradle/gradle-daemon-jvm.properties").unlink(missing_ok=True)
