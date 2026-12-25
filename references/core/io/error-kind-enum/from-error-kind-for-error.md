# `From<ErrorKind>` for `std::io::Error`, seen from `ErrorKind`

```rust
impl From<ErrorKind> for Error {
    fn from(kind: ErrorKind) -> Error;
}
```

Stable since 1.14.0.

Intended for use for errors not exposed to the user, where allocating onto
the heap (for normal construction via Error::new) is too costly.

## `from`

Converts an [`ErrorKind`](error-kind-enum.md) into an [`Error`](../error-struct/error-struct.md).

This conversion creates a new error with a simple representation of error kind.

### Examples

```rust
use std::io::{Error, ErrorKind};

let not_found = ErrorKind::NotFound;
let error = Error::from(not_found);
assert_eq!("entity not found", format!("{error}"));
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L203).
