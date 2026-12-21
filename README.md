# RealBroTV

![RealBroTV](branding/launcher.png)

Android TV browser based on [TV Bro](https://github.com/truefedex/tv-bro) under the [upstream license](LICENSE.md). This independent build uses Android System WebView and the package `com.realbrovibe.realbrotv`. Android 7.0 or later is required for version 3.2.0.

[Download the latest signed APK](https://github.com/RealBroVibe/RealBroTV/releases/latest/download/RealBroTV.apk) after the first release. Report problems in this repository's Issues.

## Updates

Every six hours and on manual dispatch, GitHub Actions checks the latest stable upstream release. For a new tag it patches a clean checkout, builds the generic WebView release, and runs the upstream updater tests. A separate runner checks the APK identity and version, signs it, verifies the signature, and publishes the APK and latest_version.json together. Failed builds leave the existing release active.

Automatic checks default to on. The browser offers the update and Android asks for approval to install it. GitHub release assets must be publicly accessible. Keep releases immutable and retain the signing key across versions. Check Actions periodically because GitHub can suspend schedules on inactive repositories.

## Build

Use JDK 21 and the Android SDK matching the upstream Gradle catalog. From a fresh checkout run

```sh
git clone --depth 1 --branch v3.2.0 https://github.com/truefedex/tv-bro upstream
python3 patch.py upstream
python3 test.py
cd upstream
./gradlew assembleGenericGeckoExcludedRelease
```

For Actions, store a base64-encoded PKCS12 file with alias `realbro` in KEYSTORE_BASE64 and its password in KEYSTORE_PASSWORD. Never commit either. Run the RealBroTV workflow manually for the first release.

## Branding

The stacked wordmark uses a globe for the final letter of Bro. The PNGs in branding are generated from icon.svg with resvg and Arial Black using `sh render.sh`. No font is bundled.
