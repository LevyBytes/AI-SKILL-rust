# `std::os::unix::process::ExitStatusExt` trait, with its methods

- Open when asking why an `ExitStatus` on Unix is more than the number a program exits with. [`std::os::unix::process::ExitStatusExt` trait: wait status and exit status](exit-status-ext-trait.md).
- Open when converting between an `ExitStatus` and the integer from `wait`, for example to build a status in a test. [`std::os::unix::process::ExitStatusExt`: `from_raw` and `into_raw`](from-raw-and-into-raw.md).
- Open when `code` returned `None` because the child was killed, and the reason must be reported. [`std::os::unix::process::ExitStatusExt`: `signal` and `core_dumped`](signal-and-core-dumped.md).
- Open when a status from `wait` with `WUNTRACED` or `WCONTINUED` says that a process was paused or resumed. [`std::os::unix::process::ExitStatusExt`: `stopped_signal` and `continued`](stopped-signal-and-continued.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
