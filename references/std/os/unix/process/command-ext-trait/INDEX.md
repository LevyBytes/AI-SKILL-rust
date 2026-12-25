# `std::os::unix::process::CommandExt` trait, with its methods

- Open when `exec` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::unix::process::CommandExt` trait](command-ext-trait.md).
- Open when a child must run as another user or group, for example when dropping root privileges. [`std::os::unix::process::CommandExt`: `uid`, `gid` and `groups`](uid-gid-and-groups.md).
- Open when a closure must run in the child between `fork` and `exec`, where only async-signal-safe calls are allowed. [`std::os::unix::process::CommandExt`: `pre_exec` and `before_exec`](pre-exec-and-before-exec.md).
- Open when the current process should be replaced by another program and never return on success. [`std::os::unix::process::CommandExt`: `exec`](exec.md).
- Open when a program must see another `argv[0]` than its path. [`std::os::unix::process::CommandExt`: `arg0`](arg0.md).
- Open when a child must leave the parent's process group or session, so that Ctrl+C in the terminal does not reach it. [`std::os::unix::process::CommandExt`: `process_group` and `setsid`](process-group-and-setsid.md).
- Open when a child must run with another root directory, and its working directory depends on that root. [`std::os::unix::process::CommandExt`: `chroot`](chroot.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
