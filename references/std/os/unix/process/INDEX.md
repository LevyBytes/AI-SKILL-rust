# `std::os::unix::process` module

- Open when a child on Unix needs its user, group, session, root directory or `argv[0]` set, or `exec` should replace the current process. [`std::os::unix::process::CommandExt` trait, with its methods](command-ext-trait/INDEX.md).
- Open when an `ExitStatus` on Unix may stand for a signal, a stop or a raw wait status in place of an exit code. [`std::os::unix::process::ExitStatusExt` trait, with its methods](exit-status-ext-trait/INDEX.md).
- Open when a process on Unix must know the PID of the process that started it. [`std::os::unix::process`: `parent_id`](parent-id.md).
- Open when a child on Unix should get SIGTERM or another chosen signal. [`std::os::unix::process::ChildExt`: `send_signal`](child-ext-send-signal.md).
- Open when a child on Unix and the processes it started must be signalled or killed together. [`std::os::unix::process::ChildExt`: `send_process_group_signal` and `kill_process_group`](child-ext-process-group-signals.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
