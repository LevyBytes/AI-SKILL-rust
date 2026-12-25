# `std::os::linux::process` module

- Open when only the module's path and purpose are wanted, not `PidFd` or its traits. [`std::os::linux::process` module](process-module.md).
- Open when a spawned child's process descriptor must be borrowed or taken on Linux. [`std::os::linux::process::ChildExt`: `pidfd` and `into_pidfd`](child-ext-trait.md).
- Open when a child should be spawned with a process descriptor on Linux so that `kill` and `wait` cannot hit a reused PID. [`std::os::linux::process::CommandExt`: `create_pidfd`](command-ext-trait.md).
- Open when killing or waiting for a Linux process through a descriptor in place of its PID, with `kill`, `wait` or `try_wait`. [`std::os::linux::process::PidFd` struct](pid-fd-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
