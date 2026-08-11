# Live Calibre acceptance

Status: passed for one private local eInk KFX fixture. The protected book,
its sidecar, its device credential, and the Calibre library are intentionally
not included or named here.

## Tested environment

- Fedora Linux
- Calibre 9.11 / Python 3.14.6
- DeDRM 10.0.9
- KFX Input 2.33.0
- KFX Output 2.19.0

## Observed baseline

The original checkout was the historical Apprentice Harper v7.2.1 lineage.
The maintained local baseline was noDRM 10.0.9. The first live attempt
identified separate boundaries rather than one generic KFX failure:

1. A bare copy of the eInk KFX caused KFX Input Gather to collect only one
   file. The KFX Input plugin requires the matching `.sdr` sidecar, including
   the voucher and attachable KFX files.
2. With the sidecar present, the plugin imported the optional Android key
   reader before it was needed. Calibre 9.11 then raised
   `ModuleNotFoundError: No module named 'Crypto'`.
3. After that import was deferred, `ion.py` reached the same Calibre import
   policy boundary. Calibre's `DeVendor` finder masked the user-site
   `Cryptodome` package, including its lazily loaded CBC/ECB modules.

## Narrow repair

- The repository was restored to the noDRM 10.0.9 source lineage.
- `k4mobidedrm.py` now imports the Android key reader only when an Android
  backup is actually supplied.
- `crypto_compat.py` loads the available AES implementation while bypassing
  only the identified Calibre `DeVendor` finder during import, and eagerly
  loads the block-mode modules required by PyCryptodome.
- No KFX parser, DRM format, key format, or unrelated workflow was redesigned.

## Acceptance evidence

Using the private KFX and its matching private `.sdr` sidecar in the local
Calibre workflow:

- KFX Input Gather collected four files.
- DeDRM found the configured eInk device key.
- The KFX voucher and DRMION container decrypted successfully.
- Calibre imported the resulting DRM-free KFX into the library.
- After restarting Calibre, the resulting KFX loaded in the Calibre E-book
  viewer and emitted `loading finished` without an exception.

This is the acceptance boundary for this fork. It is not a claim that the
original protected fixture, any other book, or any other environment works.

## Reproduce locally

Use only a book and device credential you are authorized to access. Keep the
protected input and its `.sdr` sidecar outside the repository, and provide
their paths through local shell variables or direct command arguments:

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
python3 make_release.py 10.0.9
calibre-customize --add DeDRM_plugin.zip
calibredb add --with-library=/path/to/private/calibre-library \
  /path/to/private/book.kfx
```

For an eInk KFX, the sidecar directory must be adjacent to the input using
the KFX Input naming convention. Configure the device serial in Calibre's
DeDRM settings; never place it in a command transcript, test fixture, issue,
or commit.

