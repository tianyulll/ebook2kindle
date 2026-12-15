# Release procedure

Release binaries are GitHub attachments. Do not commit `dist/`, `build/`, Python bytecode, or `.DS_Store` files.

## Choose the version

Use semantic versions in `VERSION`, changelog headings, tags, release notes, and asset names. Stable versions use `MAJOR.MINOR.PATCH` and tags such as `v1.0.1`. Mark versions with pre-release suffixes as GitHub pre-releases.

## Verify and package

Use the `ebook` Conda environment (Python 3.12) on the target architecture:

```bash
conda activate ebook
python -m pip install -r requirements.txt
python -B -m unittest discover -s test -p 'test*.py' -v
PROJECT_PYTHON="$(command -v python)" ./build.sh
unzip -tq dist/ebook2kindle.zip
codesign --verify --deep --strict dist/ebook2kindle.app
```

Confirm that `CFBundleShortVersionString` and `CFBundleVersion` match `VERSION`. Inspect the drop area, populated queue, cover style controls, and both Settings pages, including at the minimum window size. Convert English and Chinese TXT samples and inspect the embedded light-background covers on a grayscale display. Verify that the Amazon Send to Kindle link opens the official HTTPS page. Confirm chapter filtering, output-collision, and SMTP retry regressions are covered by the passing tests. Record outstanding live SMTP and clean-machine checks in the release notes.

The macOS ZIP targets Apple Silicon (`arm64`) running macOS 13 or later. PyInstaller applies an ad-hoc signature. Developer ID signing and notarization remain pending.

```bash
release_tag="v$(cat VERSION)"
release_zip="ebook2kindle-${release_tag}-macos-arm64.zip"
cp dist/ebook2kindle.zip "dist/$release_zip"
(cd dist && shasum -a 256 "$release_zip" > SHA256SUMS.txt && shasum -a 256 -c SHA256SUMS.txt)
```

## Publish

1. Update `VERSION`, the changelog, English README, Chinese guide, and version-specific release notes.
2. Review and commit the intended source and documentation changes. Push the source commit; never force-push to publish a release.
3. Tag that exact commit with the version prefixed by `v`, then push the tag.
4. Create a GitHub release targeting the tag with the corresponding notes in `docs/releases/`. Mark stable versions as regular releases.
5. Attach the versioned ZIP and `SHA256SUMS.txt` before publishing. Preserve older releases and their assets.
6. Verify that the published release shows both attachments and the correct tag/commit.

With an authenticated GitHub CLI, steps 4–5 can be performed from the repository root:

```bash
release_tag="v$(cat VERSION)"
gh release create "$release_tag" \
  "dist/ebook2kindle-${release_tag}-macos-arm64.zip" dist/SHA256SUMS.txt \
  --verify-tag --latest \
  --title "ebook2kindle $release_tag" \
  --notes-file "docs/releases/$release_tag.md"
```

Retain the signing, architecture, and verification caveats in stable release notes until those constraints change.
