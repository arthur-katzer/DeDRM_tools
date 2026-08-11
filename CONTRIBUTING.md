# Development and publication notes

This is an experimental fork. Keep changes small and tied to a reproducible
failure. The real Calibre/KFX acceptance workflow is the regression boundary;
do not broaden compatibility claims without a new test and evidence.

## Clean-checkout validation

The repository uses Python's standard library for its local test harness:

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
python3 -m compileall -q DeDRM_plugin tests
python3 make_release.py 10.0.9
```

The Calibre compatibility test runs when `calibre-debug` is available and is
skipped otherwise. The release script produces a top-level
`DeDRM_tools_10.0.9.zip` containing the two plugin archives and their readme
files. Generated output is ignored by Git.

## Live acceptance discipline

Protected books, KFX `.sdr` sidecars, device serials, key files, Calibre
configuration, and local library databases must remain outside the checkout.
Use synthetic or DRM-free fixtures for automated tests whenever possible.
The live fixture is local evidence only and must never be added to an issue,
pull request, release artifact, or repository history.

Record the tested Calibre/plugin versions, the first failing boundary, the
smallest repair, and the observed acceptance result. Mark every other
platform, format, and acquisition path as unverified until it has evidence.

## Attribution and licensing

Do not remove upstream copyright headers, URLs, license declarations, or
historical context when modifying code. This is a multi-origin tree: the
main plugin files identify GPL v3, while some components retain separate
license notices. See [LICENSES.md](LICENSES.md) before redistributing a
changed component.

