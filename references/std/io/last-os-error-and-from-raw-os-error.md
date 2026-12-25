# `io::Error`: `last_os_error` and `from_raw_os_error`

## `last_os_error`

```rust
pub fn last_os_error() -> Error
```

`impl Error`. Stable since 1.0.0.

Returns an error representing the last OS error which occurred.

This function reads the value of `errno` for the target platform (e.g.
`GetLastError` on Windows) and will return a corresponding instance of
[`Error`](../../core/io/error-struct/error-struct.md) for the error code.

This should be called immediately after a call to a platform function,
otherwise the state of the error value is indeterminate. In particular,
other standard library functions may call platform functions that may
(or may not) reset the error value even if they succeed.

### Examples

```rust
use std::io::Error;

let os_error = Error::last_os_error();
println!("last OS error: {os_error:?}");
```

## `from_raw_os_error`

```rust
pub fn from_raw_os_error(code: RawOsError) -> Error
```

`impl Error`. Stable since 1.0.0.

Creates a new instance of an [`Error`](../../core/io/error-struct/error-struct.md) from a particular OS error code.

### Examples

On Linux:

```rust
# if cfg!(target_os = "linux") {
use std::io;

let error = io::Error::from_raw_os_error(22);
assert_eq!(error.kind(), io::ErrorKind::InvalidInput);
# }
```

On Windows:

```rust
# if cfg!(windows) {
use std::io;

let error = io::Error::from_raw_os_error(10022);
assert_eq!(error.kind(), io::ErrorKind::InvalidInput);
# }
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/error.rs#L43).
