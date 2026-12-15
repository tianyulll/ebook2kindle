from __future__ import annotations

import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from PySide6.QtWidgets import QApplication

from cover_generator import generate_cover_png
from gui import MainWindow
from txt2epub import txt_to_epub
from userConfig.css_config import generate_css


class MainWindowCoverStyleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(sys.argv[:1])

    def test_style_persists_from_controls_and_only_changes_new_epubs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            source = root / "The Last Light.txt"
            source.write_text("Some text for a new EPUB.", encoding="utf-8")
            original_epub = root / "existing.epub"
            txt_to_epub(source, original_epub, generate_css(), cover_style="circle")
            original_bytes = original_epub.read_bytes()

            with patch("userConfig.setting.get_settings_path", return_value=root / "settings.json"):
                window = MainWindow()
                self.addCleanup(window.close)
                self.assertTrue(window.cover_style_buttons["orbital"].isChecked())
                self.assertEqual(
                    {button.text() for button in window.cover_style_buttons.values()},
                    {"Circle", "Orbital", "Botanical"},
                )
                window.cover_style_buttons["botanical"].click()
                window.close()

                restored = MainWindow()
                self.addCleanup(restored.close)
                self.assertTrue(restored.cover_style_buttons["botanical"].isChecked())
                # Run the real worker synchronously to test the GUI-to-EPUB wiring.
                restored.thread_pool = SimpleNamespace(start=lambda worker: worker.run())
                restored.drop_zone.files_dropped.emit([str(source), str(original_epub)])
                restored.process_button.click()

                self.assertEqual(restored.output_by_source[str(original_epub)], str(original_epub))
                self.assertEqual(original_epub.read_bytes(), original_bytes)
                new_epub = restored.output_by_source[str(source)]
                with zipfile.ZipFile(new_epub) as archive:
                    self.assertEqual(
                        archive.read("EPUB/cover.png"),
                        generate_cover_png(source.stem, "Unknown", cover_style="botanical"),
                    )


if __name__ == "__main__":
    unittest.main()
