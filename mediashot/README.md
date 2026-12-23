# MediaShot website versioning

The stable URLs `/mediashot/` and `/mediashot/privacy.html` always show the current documentation. Documentation revisions are separate from app marketing versions.

- `versions/1.0/` preserves the previously published pages dated November 22, 2026.
- `versions/2.0/` preserves the December 2, 2026 update for the iOS app version 1.1 changes.
- `versions/2.1/` corrects Android feature coverage and adds Google Play purchase information.
- `versions/2.2/` lists the current app versions (iPhone & iPad 1.1, Android 1.0) and notes that iOS unlocks features when no rewarded ad is available.
- `versions/2.3/` covers MediaShot 2.0 on iPhone, iPad and Mac: Mac (no ads, no Firebase), 2.0 ad timing and the home-screen native ad, Lifetime, microphone, on-device speech, add-only Photos, and Firebase IDFA use on iOS after tracking is allowed.
- `versions/2.4/` covers MediaShot 2.0 on Android: saved projects (with media copies and voiceovers), Save to Gallery and the home-screen native ad on Android.
- `versions/index.html` lists revisions and their changes.

Each archive freezes both pages, CSS, JavaScript and the icon. Archive links use that revision’s own assets and corresponding pages. A notice links back to current documentation; archived pages are marked `noindex`. `version.json` records the source commit before snapshot creation and the SHA-256 hashes of the original source files, before archive banners and URL rewrites.

## Publishing the next revision

1. Never edit an existing version directory. If the current pages are not yet archived, snapshot them before editing.
2. Edit the current pages and update their documentation version, date and change notes. Keep Android and iOS claims distinct where behavior differs.
3. Run from the repository root, using a new documentation version:

   ```sh
   python3 scripts/archive-mediashot.py 3.0 YYYY-MM-DD 'Describe the changes'
   ```

4. Check local links and anchors, review the content, then commit the current pages, new archive, and regenerated history together. Push to `main` for GitHub Pages to publish.

The snapshot command refuses to overwrite an existing revision. It regenerates the history from archived metadata. Git history additionally tracks every source change.
