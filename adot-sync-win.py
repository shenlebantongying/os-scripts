from adot import *
from os import getenv

init("~/os-scripts/home")

sync("~/Documents/PowerShell/Microsoft.PowerShell_profile.ps1")

sync("~/.gitignore_global")

# add ~ as HOME to env var
sync("~/.emacs.d/init.el")
sync("~/.emacs.d/early-init.el")
sync("~/.emacs.d/user-lisp/mprogn.el")

sync_file_to("~/.config/nushell/config.nu", "~/AppData/Roaming/nushell/config.nu")

if appdata_roaming := getenv("APPDATA"):
    sync_file_to(
        "~/.config/harper-ls/dictionary.txt",
        str(Path(appdata_roaming) / "harper-ls" / "dictionary.txt"),
    )
