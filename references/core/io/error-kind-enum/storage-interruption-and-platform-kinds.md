# `ErrorKind` variants from `StorageFull` to `Other`: storage, busy resources, interruption, memory and unsupported operations

**`StorageFull`**: The underlying storage (typically, a filesystem) is full.

This does not include out of quota errors.

**`NotSeekable`**: Seek on unseekable file.

Seeking was attempted on an open file handle which is not suitable for seeking - for
example, on Unix, a named pipe opened with `File::open`.

**`QuotaExceeded`**: Filesystem quota or some other kind of quota was exceeded.

**`FileTooLarge`**: File larger than allowed or supported.

This might arise from a hard limit of the underlying filesystem or file access API, or from
an administratively imposed resource limitation.  Simple disk full, and out of quota, have
their own errors.

**`ResourceBusy`**: Resource is busy.

**`ExecutableFileBusy`**: Executable file is busy.

An attempt was made to write to a file which is also in use as a running program.  (Not all
operating systems detect this situation.)

**`Deadlock`**: Deadlock (avoided).

A file locking operation would result in deadlock.  This situation is typically detected, if
at all, on a best-effort basis.

**`CrossesDevices`**: Cross-device or cross-filesystem (hard) link or rename.

**`TooManyLinks`**: Too many (hard) links to the same filesystem object.

The filesystem does not support making so many hardlinks to the same file.

**`InvalidFilename`**: A filename was invalid.

This error can also occur if a length limit for a name was exceeded.

**`ArgumentListTooLong`**: Program argument list too long.

When trying to run an external program, a system or process limit on the size of the
arguments would have been exceeded.

**`Interrupted`**: This operation was interrupted.

Interrupted operations can typically be retried.

**`Unsupported`**: This operation is unsupported on this platform.

This means that the operation can never succeed.

**`UnexpectedEof`**: An error returned when an operation could not be completed because an
"end of file" was reached prematurely.

This typically means that an operation could only succeed if it read a
particular number of bytes but only a smaller number of bytes could be
read.

**`OutOfMemory`**: An operation could not be completed, because it failed
to allocate enough memory.

**`InProgress`**: The operation was partially successful and needs to be checked
later on due to not blocking.

Nightly-only: `io_error_inprogress`.

**`TooManyOpenFiles`**: The process or the whole system has reached its limit on the number of
open files or sockets.

Nightly-only: `io_error_too_many_open_files`.

**`InputOutputError`**: A low-level input/output error.

This usually indicates a hardware or device-level failure, such as a bad
disk sector or a removed device, but the operating system may also report
it for other low-level I/O conditions.

Nightly-only: `io_error_input_output_error`.

**`Other`**: A custom error that does not fall under any other I/O error kind.

This can be used to construct your own [`Error`](../error-struct/error-struct.md)s that do not match any
[`ErrorKind`](error-kind-enum.md).

This [`ErrorKind`](error-kind-enum.md) is not used by the standard library.

Errors from the standard library that do not fall under any of the I/O
error kinds cannot be `match`ed on, and will only match a wildcard (`_`) pattern.
New [`ErrorKind`](error-kind-enum.md)s might be added in the future for some of those.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L769).
