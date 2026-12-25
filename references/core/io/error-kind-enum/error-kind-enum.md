# `std::io::ErrorKind` enum and how to match on it

## `std::io::ErrorKind` enum

```rust
#[non_exhaustive]
pub enum ErrorKind {
    NotFound,
    PermissionDenied,
    ConnectionRefused,
    ConnectionReset,
    HostUnreachable,
    NetworkUnreachable,
    ConnectionAborted,
    NotConnected,
    AddrInUse,
    AddrNotAvailable,
    NetworkDown,
    BrokenPipe,
    AlreadyExists,
    WouldBlock,
    NotADirectory,
    IsADirectory,
    DirectoryNotEmpty,
    ReadOnlyFilesystem,
    FilesystemLoop,
    StaleNetworkFileHandle,
    InvalidInput,
    InvalidData,
    TimedOut,
    WriteZero,
    StorageFull,
    NotSeekable,
    QuotaExceeded,
    FileTooLarge,
    ResourceBusy,
    ExecutableFileBusy,
    Deadlock,
    CrossesDevices,
    TooManyLinks,
    InvalidFilename,
    ArgumentListTooLong,
    Interrupted,
    Unsupported,
    UnexpectedEof,
    OutOfMemory,
    InProgress,
    TooManyOpenFiles,
    InputOutputError,
    Other,
    // some variants omitted
}
```

`std::io::ErrorKind`, also `core::io::ErrorKind`.

Stable since 1.0.0.

A list specifying general categories of I/O error.

This list is intended to grow over time and it is not recommended to
exhaustively match against it.

It is used with the [`io::Error`](../error-struct/error-struct.md) type.

## Handling errors and matching on `ErrorKind`

In application code, use `match` for the `ErrorKind` values you are
expecting; use `_` to match "all other errors".

In comprehensive and thorough tests that want to verify that a test doesn't
return any known incorrect error kind, you may want to cut-and-paste the
current full list of errors from here into your test code, and then match
`_` as the correct case. This seems counterintuitive, but it will make your
tests more robust. In particular, if you want to verify that your code does
produce an unrecognized error kind, the robust solution is to check for all
the recognized error kinds and fail in those cases.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L769).
