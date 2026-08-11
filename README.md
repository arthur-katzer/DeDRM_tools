# DeDRM_tools — experimental fork

This repository is an experimental fork based on the noDRM DeDRM_tools 10.0.9
source snapshot. noDRM is the maintained lineage of the original Apprentice
Harper project; the original repository remains the historical upstream and
its attribution and source history are preserved.

This fork is not an official noDRM release and does not claim universal
compatibility. Its publication boundary is deliberately narrow: one real
eInk KFX import-and-open workflow has been verified on Fedora Linux with
Calibre 9.11, Python 3.14.6, DeDRM 10.0.9, KFX Input 2.33.0, and KFX Output
2.19.0. The protected book and its device credentials are private local test
fixtures and are not part of this repository.

The verified workflow required the KFX Input plugin's matching `.sdr` sidecar
and a locally configured eInk Kindle serial. After import, the resulting
book opened in the Calibre E-book viewer after restarting Calibre. See
[the live acceptance record](docs/live-acceptance.md) for the evidence and
known boundary conditions.

The following remain unverified by this fork: other operating systems, Calibre
versions, Python versions, KFX Input versions, other eInk acquisition paths,
non-KFX formats, and the Adobe, Barnes & Noble, and Kobo/Obok paths.
Upstream documentation describes the broader historical project, but it is
not evidence for this experimental fork.

## Build and test

From a clean checkout with Python 3:

```sh
python3 -m unittest discover -s tests -p 'test_*.py'
python3 make_release.py 10.0.9
```

The second command creates `DeDRM_tools_10.0.9.zip`. Extract it before
installing `DeDRM_plugin.zip` and, if needed, `Obok_plugin.zip` with
`calibre-customize`. Do not commit generated archives, Calibre configuration,
device serials, keys, sidecars, or ebook files; the repository ignores these
local artifacts. See [development and publication notes](CONTRIBUTING.md).

## Attribution and licensing

This tree contains code from multiple upstream contributors and retains the
per-file copyright and license notices. The main plugins identify the GNU GPL
v3; some historical components carry their own notices. No blanket license is
asserted for files whose headers specify another license. See
[LICENSES.md](LICENSES.md) and the preserved upstream references in the
source tree.

# Upstream README from Apprentice Harper

# Original README from Apprentice Harper

This is a repository that tracks all the scripts and other tools for removing DRM from ebooks that I could find, committed in date order as best as I could manage. (Except for the Requiem tools for Apple's iBooks, and Convert LIT for Microsoft's .lit ebooks.) This includes the tools from a time before Apprentice Alf had a blog, and continues through to when Apprentice Harper (with help) took over maintenance of the tools.

The individual scripts are now released as two plugins for calibre: DeDRM and Obok. 
The DeDRM plugin handles books that use Amazon DRM, Adobe Digital Editions DRM, Barnes & Noble DRM, and some historical formats.
The Obok plugin handles Kobo DRM.

Users with calibre 5.x or later should use release 7.2.0 or later of the tools.
Users with calibe 4.x or earlier should use release 6.8.x of the tools.

For the latest Amazon KFX format, users of the calibre plugin should also install the KFX Input plugin from the standard calibre plugin menu. It's also available from the MobileRead thread here: https://www.mobileread.com/forums/showthread.php?t=291290

Note that Amazon changes the DRM for KFX files frequently. What works for KFX today might not work tomorrow.

I welcome contributions from others to improve these tools, from expanding the range of books handled, improving key retrieval,  to just general bug fixes, speed improvements and UI enhancements.

I urge people to read the FAQs. But to cover the most common: Do remember to unzip the downloaded archive to get the plugin (beta versions may be just the plugin  don't unzip that). You can't load the whole tools archive into calibre.

My special thanks to all those developers who have done the hard work of reverse engineering to provide the initial tools.

Apprentice Harper.
