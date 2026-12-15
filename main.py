import os
import sys

from rich.console import Console, Group
from rich.panel import Panel
from rich.text import Text
from rich.theme import Theme
from rich.align import Align
from rich.columns import Columns

from pathlib import Path

# Theme definition
theme = Theme(
    {
        "titulos_destacados": "bold plum2",
        "informacion_positiva": "italic navajo_white3",
        "información_secundaria": "italic steel_blue",
        "advertencias": "underline dark_red",
    }
)

# Console creation
console = Console(theme=theme)

# Banner definition
ascii_design = r"""
        _ _      _   _            
   __ _| | | ___| |_| |___      __
  / _` | | |/ _ \ __| __\ \ /\ / /
 | (_| | | |  __/ |_| |_ \ V  V / 
  \__,_|_|_|\___|\__|\__| \_/\_/ 

    """

banner_text = Text("personal developer workspace\n", style="información_secundaria")
banner = Group(
    Align.center(Text(ascii_design, style="titulos_destacados")),
    Align.center(banner_text),
)

# Welcome message definition
welcome_message = Text.assemble(
    ("hello, alle!\n", "titulos_destacados"),
    ("your development environment is ready.", "información_secundaria"),
)

# Paths, .venv and python version
venv = str(os.environ.get("VIRTUAL_ENV"))
directory = str(Path(__file__).parent.resolve())
python_version = sys.version.split()[0]

# Workspace information
workspace_dict = {
    "Project": "Terminal Dashboard",
    "Environment": venv,
    "Directory": directory,
    "Python": python_version,
}

keys = list(workspace_dict)
values = list(workspace_dict.values())


categories = Text.assemble(
    (keys[0] + "\n", "informacion_positiva"),
    (keys[1] + "\n", "informacion_positiva"),
    (keys[2] + "\n", "informacion_positiva"),
    (keys[3], "informacion_positiva"),
)

text = Text.assemble(
    (values[0] + "\n", "informacion_positiva"),
    (values[1] + "\n", "informacion_positiva"),
    (values[2] + "\n", "informacion_positiva"),
    (values[3], "informacion_positiva"),
)

columns_workspace = Columns([categories, text], padding=8)

# Workspace panel definition
workspace = Panel(columns_workspace, title="WORKSPACE", expand=False)


group = Group(banner, welcome_message, workspace)

console.print(group)
