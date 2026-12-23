import pathlib
import tempfile
import unittest
from unittest.mock import patch

import ApodBackgroundSetter


class GetImageExtensionTest(unittest.TestCase):
    def test_ignores_the_query_string(self):
        extension = ApodBackgroundSetter._get_image_extension(
            "https://example.com/a.b/apod.jpg?w=1772&h=1182"
        )

        self.assertEqual(extension, "jpg")

    def test_returns_an_empty_string_without_an_extension(self):
        extension = ApodBackgroundSetter._get_image_extension(
            "https://example.com/apod"
        )

        self.assertEqual(extension, "")


class GetImagePathTest(unittest.TestCase):
    def test_uses_the_user_data_directory(self):
        with (
            tempfile.TemporaryDirectory() as data_dir,
            patch.object(
                ApodBackgroundSetter.platformdirs,
                "user_data_path",
                return_value=pathlib.Path(data_dir),
            ) as user_data_path,
        ):
            path = ApodBackgroundSetter._get_image_path("png")

        self.assertEqual(path, pathlib.Path(data_dir) / "img.png")
        user_data_path.assert_called_once_with(
            "ApodBackgroundSetter", appauthor=False, ensure_exists=True
        )


if __name__ == "__main__":
    unittest.main()
