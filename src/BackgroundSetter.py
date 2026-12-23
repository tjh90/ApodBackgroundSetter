import ctypes
import os
import subprocess

# Win32 SystemParametersInfo action and flags. The flags save the wallpaper to the
# user profile, so that it survives signing out, and notify running applications.
_SPI_SETDESKWALLPAPER = 0x0014
_SPIF_UPDATEINIFILE = 0x01
_SPIF_SENDCHANGE = 0x02


def set_background_image(img_path: str):
    """
    Sets the background image of the application.

    Args:
        img_path (str): The path to the image file to be set as the background.
    Raises:
        OSError: If Windows rejects the change, or feh is not installed.
        subprocess.CalledProcessError: If feh fails.
    """

    img_abs_path = os.path.abspath(img_path)
    if os.name == "nt":
        _set_windows_background_image(img_abs_path)
    else:
        _set_linux_background_image(img_abs_path)


def _set_windows_background_image(path_to_image):
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    if not user32.SystemParametersInfoW(
        _SPI_SETDESKWALLPAPER,
        0,
        path_to_image,
        _SPIF_UPDATEINIFILE | _SPIF_SENDCHANGE,
    ):
        raise ctypes.WinError(ctypes.get_last_error())


def _set_linux_background_image(path_to_image):
    subprocess.run(["feh", "--bg-max", path_to_image], check=True)
