import pathlib
import shutil
import subprocess
import unittest


PLUGIN_DIR = pathlib.Path(__file__).parents[1] / "DeDRM_plugin"


class CalibreCompatibilityTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("calibre-debug"), "Calibre is not installed")
    def test_k4_module_import_does_not_require_android_crypto_at_import_time(self):
        command = (
            "import sys; "
            f"sys.path.insert(0, {str(PLUGIN_DIR)!r}); "
            "import k4mobidedrm"
        )
        subprocess.run(["calibre-debug", "-c", command], check=True)


if __name__ == "__main__":
    unittest.main()
