#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Copyright © 2026 contributors to this experimental fork.
# This file is distributed under the GNU GPL v3 as part of DeDRM_tools.
# See LICENSES.md in the repository root and the preserved source notices.

"""Load the AES primitives used by the Kindle DRM readers.

Calibre 9 vendors ``Cryptodome`` imports through a compatibility finder that
expects a separately named ``Crypto`` package.  Some valid Calibre
installations instead provide ``Cryptodome`` in the user site-packages
directory.  The finder masks that package, so imports fail even though the
required implementation is installed.
"""

import sys


def _load_ciphers():
    """Import the cipher modules and their lazily loaded block modes."""

    from Cryptodome.Cipher import AES, DES, _mode_cbc, _mode_ecb
    from Cryptodome.Util.py3compat import bchr
    return AES, DES, bchr


def load_crypto():
    """Return ``(AES, DES, bchr)`` without changing the active import policy."""

    try:
        return _load_ciphers()
    except ImportError as original_error:
        pass

    # Calibre's DeVendor finder maps Cryptodome to Crypto.  Temporarily
    # bypass only that finder so an installed Cryptodome package can be used.
    original_meta_path = sys.meta_path[:]
    sys.meta_path[:] = [
        finder for finder in original_meta_path
        if not (
            type(finder).__name__ == "DeVendor"
            and type(finder).__module__ == "calibre.constants"
        )
    ]
    try:
        try:
            return _load_ciphers()
        except ImportError:
            from Crypto.Cipher import AES, DES
            from Crypto.Util.py3compat import bchr
        return AES, DES, bchr
    except ImportError:
        raise original_error
    finally:
        sys.meta_path[:] = original_meta_path


AES, DES, bchr = load_crypto()
