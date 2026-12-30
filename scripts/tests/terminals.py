"""A real terminal for the tests: start a program in it, press keys and read what stands on the screen.

On Windows that is a hidden console. Only a process that belongs to a console can read it, so this file also runs as a small
helper: python terminals.py PID read | press | break. Elsewhere it is a pseudo-terminal, whose output is replayed here."""
import json
import os
import re
import subprocess
import sys
import threading
import time

WINDOWS = os.name == "nt"
COLUMNS, ROWS = 150, 40


class Terminal:
    """A program that runs in a terminal of its own."""

    def __init__(self, command, cwd, env=None):
        env = {k: v for k, v in {**os.environ, "TERM": "xterm", **(env or {})}.items() if k not in ("CI", "NO_COLOR") or env and k in env}
        self.output, self.code = b"", None
        if WINDOWS:
            start = subprocess.STARTUPINFO(dwFlags=subprocess.STARTF_USESHOWWINDOW, wShowWindow=0)
            self.process = subprocess.Popen(command, cwd=cwd, env=env, startupinfo=start, creationflags=subprocess.CREATE_NEW_CONSOLE)
            return
        import fcntl
        import pty
        import struct
        import termios
        self.pid, self.master = pty.fork()
        if not self.pid:
            os.chdir(cwd)
            os.execvpe(command[0], command, env)
        fcntl.ioctl(self.master, termios.TIOCSWINSZ, struct.pack("HHHH", ROWS, COLUMNS, 0, 0))
        self.settings = termios.tcgetattr(self.master)
        self.reader = threading.Thread(target=self.collect, daemon=True)
        self.reader.start()

    def collect(self):
        while True:
            try:
                got = os.read(self.master, 65536)
            except OSError:
                return
            if not got:
                return
            self.output += got

    def help(self, what):
        done = subprocess.run([sys.executable, "-B", __file__, str(self.process.pid), what], capture_output=True, timeout=30,
                              creationflags=subprocess.CREATE_NO_WINDOW)
        return json.loads(done.stdout) if done.returncode == 0 else None

    def press(self, key="x"):
        if WINDOWS:
            self.help("press")
        else:
            os.write(self.master, key.encode())

    def interrupt(self):
        """Ctrl+C."""
        if WINDOWS:
            self.help("break")
        else:
            os.write(self.master, b"\x03")

    def lines(self):
        """The lines on the screen down to the cursor, the last one without its line break yet."""
        return self.help("read") if WINDOWS else replay(self.output.decode("utf-8", "replace"))

    def wait_for(self, text, seconds=20):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            lines = self.lines() or []
            if any(text in line for line in lines):
                return lines
            if self.ended():
                break
            time.sleep(0.05)
        raise AssertionError(f"{text!r} did not come up; the screen has: {(self.lines() or [])[-12:]}")

    def ended(self):
        if self.code is None:
            if WINDOWS:
                self.code = self.process.poll()
            else:
                pid, status = os.waitpid(self.pid, os.WNOHANG)
                self.code = os.waitstatus_to_exitcode(status) if pid else None
        return self.code is not None

    def wait(self, seconds=60):
        end = time.monotonic() + seconds
        while not self.ended():
            if time.monotonic() > end:
                self.close()
                raise AssertionError("the program did not end")
            time.sleep(0.02)
        if not WINDOWS:
            self.reader.join(30)  # on a busy computer the last output can come late
            if self.reader.is_alive():
                raise AssertionError("the program has ended, and its terminal is still open")
        return self.code

    def close(self):
        if WINDOWS:
            self.process.kill()
            self.process.wait()
            return
        if not self.ended():
            os.kill(self.pid, 9)
            os.waitpid(self.pid, 0)
            self.code = -9
        self.reader.join(2)  # it ends when nobody has the other side of the terminal open any more
        if self.master is not None:
            os.close(self.master)
            self.master = None


def replay(text):
    """What a terminal shows after this output. Knows line breaks, returns, erasing to the end of the line, and colors."""
    lines, column = [""], 0
    for piece in re.findall(r"\x1b\[[0-9;?]*[A-Za-z]|[\r\n]|[^\x1b\r\n]+", text):
        if piece == "\r":
            column = 0
        elif piece == "\n":
            lines.append("")
            column = 0
        elif piece == "\x1b[K":
            lines[-1] = lines[-1][:column]
        elif not piece.startswith("\x1b"):
            lines[-1] = lines[-1][:column].ljust(column) + piece + lines[-1][column + len(piece):]
            column += len(piece)
    return lines


def helper(pid, what):
    import ctypes
    from ctypes import wintypes
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateFileW.restype = wintypes.HANDLE
    k.FreeConsole()
    if not k.AttachConsole(pid):
        return 1
    if what == "break":
        k.SetConsoleCtrlHandler(None, True)  # the helper belongs to the console now and would get it too
        k.GenerateConsoleCtrlEvent(0, 0)
        time.sleep(0.1)
        print("null")
        return 0

    class Info(ctypes.Structure):
        _fields_ = [("size", wintypes._COORD), ("cursor", wintypes._COORD), ("attributes", wintypes.WORD),
                    ("window", wintypes.SMALL_RECT), ("largest", wintypes._COORD)]

    class Key(ctypes.Structure):
        _fields_ = [("type", wintypes.WORD), ("down", wintypes.BOOL), ("repeat", wintypes.WORD), ("code", wintypes.WORD),
                    ("scan", wintypes.WORD), ("char", wintypes.WCHAR), ("state", wintypes.DWORD)]

    if what == "press":
        keys = wintypes.HANDLE(k.CreateFileW("CONIN$", 0xC0000000, 3, None, 3, 0, None))
        done = wintypes.DWORD()
        k.WriteConsoleInputW(keys, ctypes.byref(Key(1, True, 1, 0x58, 0x2D, "x", 0)), 1, ctypes.byref(done))
        print("null")
        return 0
    screen = wintypes.HANDLE(k.CreateFileW("CONOUT$", 0xC0000000, 3, None, 3, 0, None))
    info = Info()
    while True:  # until nothing was printed between asking for the cursor and reading the text
        k.GetConsoleScreenBufferInfo(screen, ctypes.byref(info))
        wide, count = info.size.X, info.cursor.Y + 1
        text, got = ctypes.create_unicode_buffer(wide * count + 1), wintypes.DWORD()
        k.ReadConsoleOutputCharacterW(screen, text, wide * count, wintypes._COORD(0, 0), ctypes.byref(got))
        k.GetConsoleScreenBufferInfo(screen, ctypes.byref(info))
        if info.cursor.Y + 1 == count:
            break
    print(json.dumps([text[i * wide:(i + 1) * wide].rstrip() for i in range(count)]))
    return 0


if __name__ == "__main__":
    sys.exit(helper(int(sys.argv[1]), sys.argv[2]))
