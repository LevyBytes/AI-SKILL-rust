# `std::io::Error`: `kind`

```rust
#[must_use]
pub fn kind(&self) -> ErrorKind
```

`impl Error`. Stable since 1.0.0.

Returns the corresponding [`ErrorKind`](../error-kind-enum/error-kind-enum.md) for this error.

This may be a value set by Rust code constructing custom `io::Error`s,
or if this `io::Error` was sourced from the operating system,
it will be a value inferred from the system's error encoding.
See [`last_os_error`](../../../std/io/last-os-error-and-from-raw-os-error.md#last_os_error) for more details.

## Examples

```rust
use std::io::{Error, ErrorKind};

fn print_error(err: Error) {
    println!("{:?}", err.kind());
}

fn main() {
    // As no error has (visibly) occurred, this may print anything!
    // It likely prints a placeholder for unidentified (non-)errors.
    print_error(Error::last_os_error());
    // Will print "AddrInUse".
    print_error(Error::new(ErrorKind::AddrInUse, "oh no!"));
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L472).
