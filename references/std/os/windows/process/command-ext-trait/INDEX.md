# `std::os::windows::process::CommandExt` trait, with its methods

- Open when `creation_flags` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::windows::process::CommandExt` trait](command-ext-trait.md).
- Open when starting a process on Windows without a console window, minimized, suspended or on another desktop. [`std::os::windows::process::CommandExt`: `creation_flags`, `show_window`, `desktop` and the `startupinfo` methods](creation-flags-window-and-startup-info.md).
- Open when a Windows program such as `cmd.exe` or `msiexec` parses its command line in its own way. [`std::os::windows::process::CommandExt`: command lines with `raw_arg` and `force_quotes`](arguments-raw-arg-and-force-quotes.md).
- Open when a child process on Windows must not receive the parent's handles, or its pipes need overlapped I/O. [`std::os::windows::process::CommandExt`: `inherit_handles` and `async_pipes`](inherit-handles-and-async-pipes.md).
- Open when starting a child on Windows with a prepared `ProcThreadAttributeList`. [`std::os::windows::process::CommandExt`: `spawn_with_attributes`](spawn-with-attributes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
