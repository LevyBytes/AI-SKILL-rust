# `io::Error`: creating one with `new` and `other`

## `new`

```rust
pub fn new<E>(kind: ErrorKind, error: E) -> Error
where
    E: Into<Box<dyn Error + Send + Sync>>
```

`impl Error`. Stable since 1.0.0.

Creates a new I/O error from a known kind of error as well as an
arbitrary error payload.

This function is used to generically create I/O errors which do not
originate from the OS itself. The `error` argument is an arbitrary
payload which will be contained in this [`Error`](../../core/io/error-struct/error-struct.md).

Note that this function allocates memory on the heap.
If no extra payload is required, use the `From` conversion from
`ErrorKind`.

### Examples

```rust
use std::io::{Error, ErrorKind};

// errors can be created from strings
let custom_error = Error::new(ErrorKind::Other, "oh no!");

// errors can also be created from other errors
let custom_error2 = Error::new(ErrorKind::Interrupted, custom_error);

// creating an error without payload (and without memory allocation)
let eof_error = Error::from(ErrorKind::UnexpectedEof);
```

## `other`

```rust
pub fn other<E>(error: E) -> Error
where
    E: Into<Box<dyn Error + Send + Sync>>
```

`impl Error`. Stable since 1.74.0.

Creates a new I/O error from an arbitrary error payload.

This function is used to generically create I/O errors which do not
originate from the OS itself. It is a shortcut for [`Error::new`](#new)
with [`ErrorKind::Other`](../../core/io/error-kind-enum/error-kind-enum.md).

### Examples

```rust
use std::io::Error;

// errors can be created from strings
let custom_error = Error::other("oh no!");

// errors can also be created from other errors
let custom_error2 = Error::other(custom_error);
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/error.rs#L42).
