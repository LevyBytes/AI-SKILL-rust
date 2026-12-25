# `std::fs` module and time-of-check to time-of-use races

Module `std::fs`. Stable since 1.0.0.

Filesystem manipulation operations.

This module contains basic methods to manipulate the contents of the local
filesystem. All methods in this module represent cross-platform filesystem
operations. Extra platform-specific functionality can be found in the
extension traits of `std::os::$platform`.

## Time of Check to Time of Use (TOCTOU)

Many filesystem operations are subject to a race condition known as "Time of Check to Time of Use"
(TOCTOU). This occurs when a program checks a condition (like file existence or permissions)
and then uses the result of that check to make a decision, but the condition may have changed
between the check and the use.

For example, checking if a file exists and then creating it if it doesn't is vulnerable to
TOCTOU - another process could create the file between your check and creation attempt.

Another example is with symbolic links: when removing a directory, if another process replaces
the directory with a symbolic link between the check and the removal operation, the removal
might affect the wrong location. This is why operations like [`remove_dir_all`](remove-dir-all-function.md) need to use
atomic operations to prevent such race conditions.

To avoid TOCTOU issues:

- Be aware that metadata operations (like [`metadata`](metadata-and-symlink-metadata.md#metadata) or [`symlink_metadata`](metadata-and-symlink-metadata.md#symlink_metadata)) may be affected by
changes made by other processes.
- Use atomic operations when possible (like [`File::create_new`](file-struct/create-new.md) instead of checking existence then creating).
- Keep file open for the duration of operations.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs).
