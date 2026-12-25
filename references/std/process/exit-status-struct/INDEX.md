# `std::process::ExitStatus` struct and its methods

- Open when a value from `status` or `wait` must be stored, printed or compared; it differs from the `ExitCode` that `main` returns. [`std::process::ExitStatus` struct and its default value](exit-status-struct.md).
- Open when code must act on whether a command failed, as a `bool` or as an error for `?`. [`ExitStatus`: `success` and `exit_ok`](success-and-exit-ok.md).
- Open when the number a command exited with is needed, or `None` appears on Unix after a signal. [`ExitStatus`: `code`](code.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
