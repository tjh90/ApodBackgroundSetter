import os
import subprocess
import unittest
from unittest.mock import Mock, patch

import BackgroundSetter

# SPI_SETDESKWALLPAPER, the Win32 SystemParametersInfo action that repaints the wallpaper.
_SPI_SETDESKWALLPAPER = 20
# SPIF_UPDATEINIFILE | SPIF_SENDCHANGE.
_SPIF_SAVE_AND_NOTIFY = 3


class SetBackgroundImageDispatchTest(unittest.TestCase):
    def test_dispatches_to_windows_on_nt(self):
        with (
            patch.object(BackgroundSetter.os, "name", "nt"),
            patch.object(BackgroundSetter, "_set_windows_background_image") as windows,
            patch.object(BackgroundSetter, "_set_linux_background_image") as linux,
        ):
            BackgroundSetter.set_background_image("img.jpg")

        windows.assert_called_once()
        linux.assert_not_called()

    def test_dispatches_to_linux_on_posix(self):
        with (
            patch.object(BackgroundSetter.os, "name", "posix"),
            patch.object(BackgroundSetter, "_set_windows_background_image") as windows,
            patch.object(BackgroundSetter, "_set_linux_background_image") as linux,
        ):
            BackgroundSetter.set_background_image("img.jpg")

        linux.assert_called_once()
        windows.assert_not_called()

    def test_dispatches_to_linux_on_non_nt_names(self):
        for name in ("posix", "java"):
            with (
                self.subTest(os_name=name),
                patch.object(BackgroundSetter.os, "name", name),
                patch.object(BackgroundSetter, "_set_linux_background_image") as linux,
            ):
                BackgroundSetter.set_background_image("img.jpg")

                linux.assert_called_once_with(os.path.abspath("img.jpg"))


class SetWindowsBackgroundImageTest(unittest.TestCase):
    def _set_background(self, return_value):
        """Fake the Windows-only parts of ctypes so this also runs off Windows."""
        user32 = Mock()
        user32.SystemParametersInfoW.return_value = return_value
        with (
            patch.object(
                BackgroundSetter.ctypes, "WinDLL", create=True, return_value=user32
            ),
            patch.object(
                BackgroundSetter.ctypes, "get_last_error", create=True, return_value=5
            ),
            patch.object(
                BackgroundSetter.ctypes,
                "WinError",
                create=True,
                side_effect=lambda code: OSError(code, "Fake Windows error"),
            ),
        ):
            BackgroundSetter._set_windows_background_image("img.jpg")
        return user32

    def test_saves_the_wallpaper_to_the_user_profile(self):
        user32 = self._set_background(return_value=1)

        user32.SystemParametersInfoW.assert_called_once_with(
            _SPI_SETDESKWALLPAPER, 0, "img.jpg", _SPIF_SAVE_AND_NOTIFY
        )

    def test_raises_the_windows_error_on_failure(self):
        with self.assertRaises(OSError) as context:
            self._set_background(return_value=0)

        self.assertEqual(context.exception.errno, 5)


class SetLinuxBackgroundImageTest(unittest.TestCase):
    def test_runs_feh_and_checks_its_exit_code(self):
        with patch.object(BackgroundSetter.subprocess, "run") as run:
            BackgroundSetter._set_linux_background_image("img.jpg")

        run.assert_called_once_with(["feh", "--bg-max", "img.jpg"], check=True)

    def test_propagates_a_feh_failure(self):
        error = subprocess.CalledProcessError(1, "feh")
        with (
            patch.object(BackgroundSetter.subprocess, "run", side_effect=error),
            self.assertRaises(subprocess.CalledProcessError),
        ):
            BackgroundSetter._set_linux_background_image("img.jpg")


if __name__ == "__main__":
    unittest.main()
