import inspect
import os
import subprocess
import textwrap

import pytest
from pygments import highlight
from pygments.formatters import Terminal256Formatter
from pygments.lexers import PythonLexer

SCREENSHOTS = os.environ.get("SCREENSHOTS")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1440, "height": 900},
        "record_video_size": {"width": 1280, "height": 800},
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    if SCREENSHOTS:
        return {**browser_type_launch_args, "args": ["--window-position=930,0"]}
    return browser_type_launch_args


@pytest.fixture(autouse=True)
def screenshot(page, request):
    if SCREENSHOTS:
        code = textwrap.dedent(inspect.getsource(request.function))
        code = highlight(code, PythonLexer(stripnl=False), Terminal256Formatter(style="monokai"))
        print(f"\033[2J\033[H{request.path.name}\n\n{code}")
    yield
    if SCREENSHOTS:
        page.wait_for_timeout(1500)
        file = f"{SCREENSHOTS}/{request.function.__name__}.jpg"
        subprocess.run(["import", "-window", "root", "-quality", "85", file])
