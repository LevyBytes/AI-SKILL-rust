# `std::io::const_error` macro

```rust
pub macro const_error($kind:expr, $message:expr $(,)?) {
    ...
}
```

`std::io::const_error`, also `core::io::const_error`. Nightly-only: `io_const_error`.

Creates a new I/O error from a known kind of error and a string literal.

Contrary to [`Error::new`](../../alloc/io/error-new-and-error-other.md#new), this macro does not allocate and can be used in
`const` contexts.

## Example

```rust
#![feature(io_const_error)]
use std::io::{const_error, Error, ErrorKind};

const FAIL: Error = const_error!(ErrorKind::Unsupported, "tried something that never works");

fn not_here() -> Result<(), Error> {
    Err(FAIL)
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L194).
