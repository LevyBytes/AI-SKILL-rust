"""Name items on a terminal with a progress line below them, and notice at once when a person presses a key.

Used by clean_builds.py; it has no command line of its own.
"""
from __future__ import annotations

import os
import shutil
import signal
import sys
import time

WINDOWS = os.name == "nt"
if WINDOWS:
    import ctypes
    import msvcrt
    from ctypes import wintypes
else:
    import select
    import termios
    import tty

BAR = 24  # characters between the brackets


def console_mode(stream):
    """The Windows console mode of a stream, or None when it is no console. NUL calls itself a terminal, but has no mode."""
    mode = wintypes.DWORD()
    try:
        handle = wintypes.HANDLE(msvcrt.get_osfhandle(stream.fileno()))
    except (AttributeError, OSError, ValueError):
        return None
    return mode.value if ctypes.windll.kernel32.GetConsoleMode(handle, ctypes.byref(mode)) else None


def is_terminal(stream):
    if WINDOWS:
        return console_mode(stream) is not None
    try:
        return os.isatty(stream.fileno())
    except (AttributeError, OSError, ValueError):
        return False


def understands_escapes(stream):
    """Switch on the escape sequences of a Windows console, which other terminals always understand."""
    if not WINDOWS:
        return os.environ.get("TERM", "dumb") != "dumb"
    handle = wintypes.HANDLE(msvcrt.get_osfhandle(stream.fileno()))
    return bool(ctypes.windll.kernel32.SetConsoleMode(handle, console_mode(stream) | 0x0004))


class ScreenGone(Exception):
    """What the script prints reaches nobody any more: the window was closed, or the program that reads it has ended."""


class Stop:
    """Becomes true when someone presses a key or Ctrl+C, or when the system asks the script to end.

    Inside its with block Ctrl+C no longer breaks into the middle of a step: it is noticed where the script asks, between
    two items. On Linux and macOS the terminal then passes on each key without Enter, and gets its old settings back."""

    # Ctrl+Z would only pause the script, and a terminal does not always pass on single keys after such a pause.
    KEYS = {"SIGINT": "Ctrl+C", "SIGTSTP": "Ctrl+Z", "SIGQUIT": "Ctrl+\\", "SIGBREAK": "Ctrl+Break"}

    def __init__(self):
        self.why, self.settings, self.handlers = None, None, {}

    @staticmethod
    def possible():
        """Whether a person can press a key that arrives here."""
        if not is_terminal(sys.stdin):
            return False
        try:
            return WINDOWS or os.tcgetpgrp(sys.stdin.fileno()) == os.getpgrp()  # a job in the background gets no keys
        except OSError:
            return False  # the terminal belongs to another session

    def __enter__(self):
        for name in (*self.KEYS, "SIGTERM", "SIGHUP"):
            if hasattr(signal, name):
                number = getattr(signal, name)
                self.handlers[number] = signal.signal(number, self.on_signal)
        if WINDOWS:  # a program started from Git Bash is told to ignore Ctrl+C; this ends that
            ctypes.windll.kernel32.SetConsoleCtrlHandler(None, False)
        else:
            self.settings = termios.tcgetattr(sys.stdin)
            tty.setcbreak(sys.stdin, termios.TCSANOW)
            mode = termios.tcgetattr(sys.stdin)
            mode[3] |= termios.NOFLSH  # or Ctrl+C throws away names that were printed and are not on the screen yet
            termios.tcsetattr(sys.stdin, termios.TCSANOW, mode)
        time.sleep(0.3)  # the Enter that started the script can still be on its way
        while self.key():
            pass
        return self

    def __exit__(self, *_):
        if self.settings is not None:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.settings)
        for number, handler in self.handlers.items():
            signal.signal(number, handler)

    def on_signal(self, number, _):
        key = self.KEYS.get(signal.Signals(number).name)
        self.why = self.why or (f"{key} was pressed" if key else "the system asked the script to end")

    @staticmethod
    def key():
        """Take one key, if there is one."""
        if WINDOWS:
            if not msvcrt.kbhit():
                return False
            if msvcrt.getwch() in "\0\xe0":  # a function or arrow key, which comes as two characters
                msvcrt.getwch()
            return True
        if not select.select([sys.stdin], [], [], 0)[0]:
            return False
        if not os.read(sys.stdin.fileno(), 1024):
            raise EOFError("the terminal is gone")
        return True

    def __call__(self):
        if self.why is None:
            try:
                if self.key():
                    self.why = "a key was pressed"
                    while self.key():
                        pass
            except (EOFError, OSError):
                self.why = "the terminal is gone"
        return self.why is not None


class Progress:
    """How much is done and how much is left."""

    def __init__(self, files, size, parts):
        self.files, self.size, self.parts = files, size, parts
        self.files_done, self.size_done, self.part = 0, 0, 0
        self.began = time.monotonic()

    def line(self, width):
        """[=====>.....]  41% and as much of the rest as fits, so that the line never wraps."""
        share = min(1.0, self.files_done / self.files) if self.files else 1.0
        full = int(share * BAR)
        drawn = "=" * BAR if share >= 1 else "=" * full + ">" + "." * (BAR - 1 - full)
        text = f"[{drawn}] {int(share * 100):3}%"
        more = [f"{self.files_done:,} of {self.files:,} items", self.time_left(share)]
        if share < 1:
            more += [f"{size_text(max(0, self.size - self.size_done))} left", f"folder {self.part} of {self.parts}", "any key stops"]
        for part in more:
            if len(text) + 2 + len(part) > width:
                break
            text += "  " + part
        return text

    def time_left(self, share):
        taken = time.monotonic() - self.began
        if share >= 1:
            return "finished"
        if taken < 3 or not self.files_done:
            return "timing..."
        minutes = (self.files - self.files_done) * taken / self.files_done / 60
        return "under 1 min left" if minutes < 1 else f"about {minutes:.0f} min left"


class Screen:
    """Prints lines. On a terminal the progress line stays below them; elsewhere, and with plain, there is none."""

    COLORS = {"cyan": 36, "green": 32, "yellow": 33, "red": 31}

    def __init__(self, stream=None, plain=False):
        self.stream = stream or sys.stdout
        self.live = not plain and not os.environ.get("CI") and is_terminal(self.stream) and understands_escapes(self.stream)
        self.colored = self.live and not os.environ.get("NO_COLOR")
        self.progress, self.below, self.drawn = None, "", 0.0

    def put(self, text):
        try:
            self.stream.write(text)
            self.stream.flush()
        except OSError as error:
            raise ScreenGone(str(error)) from None

    def color(self, text, name):
        return f"\x1b[{self.COLORS[name]}m{text}\x1b[0m" if self.colored and name else text

    def line(self, text="", color=None):
        """Print a line in the place of the progress line, and the progress line again below it, all at once."""
        if self.live and self.progress and time.monotonic() - self.drawn >= 0.1:
            self.refresh()
        text = "\n".join(printable(part) for part in text.split("\n"))
        self.put(("\r\x1b[K" if self.below else "") + self.color(text, color) + "\n" + self.below)

    def refresh(self):
        width = shutil.get_terminal_size().columns - 1
        self.below = self.color(self.progress.line(width), "cyan")
        self.drawn = time.monotonic()

    def status(self, text):
        """Show what is going on now in the place of the progress line, at most ten times a second."""
        if self.live and time.monotonic() - self.drawn >= 0.1:
            width, text = shutil.get_terminal_size().columns - 1, printable(text)
            self.below = text if len(text) <= width else text[:width - 3] + "..."
            self.drawn = time.monotonic()
            self.put("\r\x1b[K" + self.below)

    def clear(self):
        if self.below:
            self.put("\r\x1b[K")
        self.progress, self.below, self.drawn = None, "", 0.0

    def start(self, progress):
        if self.live:
            self.progress = progress
            self.refresh()
            self.put("\r\x1b[K" + self.below)

    def finish(self):
        """Leave the progress line as it stands now, as a line of its own."""
        if self.progress:
            self.refresh()
            self.put("\r\x1b[K" + self.below + "\n")
        self.progress, self.below, self.drawn = None, "", 0.0


def printable(text):
    """A file name can hold control characters, and a terminal would obey them."""
    return text if text.isprintable() else "".join(c if c.isprintable() else ascii(c)[1:-1] for c in text)


def size_text(size):
    """1 GB is 1024 x 1024 x 1024 bytes, as Windows shows it."""
    for unit, name in ((1 << 30, "GB"), (1 << 20, "MB")):
        if size >= unit:
            return f"{size / unit:,.1f} {name}"
    return f"{-(-size // 1024):,} KB"
