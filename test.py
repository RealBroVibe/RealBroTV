import json
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder)
    for name, code, success in [('3.2.0',88,True),('3.2.1',89,True),('3.2.0',88,False)]:
        (path/'badging.txt').write_text(f"""package: name='com.realbrovibe.realbrotv' versionCode='{code}' versionName='{name}'
sdkVersion:'24'
application-label:'RealBroTV'
""")
        result = subprocess.run([sys.executable, str(Path(__file__).resolve().with_name('feed.py')), 'v'+name],
                                cwd=path, capture_output=True)
        assert (result.returncode == 0) == success, result.stderr
        if success:
            feed = path/'latest_version.json'
            data = json.loads(feed.read_text())
            assert data['channels'][0]['latestVersionCode'] == code
            assert len(data['changelog']) == code-87
            feed.replace(path/'previous.json')
print("Feed creation, upgrade and rollback checks passed")
