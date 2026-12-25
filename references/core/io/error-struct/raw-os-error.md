# `std::io::Error`: `raw_os_error`

```rust
#[must_use]
pub fn raw_os_error(&self) -> Option<RawOsError>
```

`impl Error`. Stable since 1.0.0.

Returns the OS error that this error represents (if any).

If this [`Error`](error-struct.md) was constructed via [`last_os_error`](../../../std/io/last-os-error-and-from-raw-os-error.md#last_os_error) or
[`from_raw_os_error`](../../../std/io/last-os-error-and-from-raw-os-error.md#from_raw_os_error), then this function will return [`Some`](../../option/option-enum/option-enum.md), otherwise
it will return [`None`](../../option/option-enum/option-enum.md).

## Examples

```rust
use std::io::{Error, ErrorKind};

fn print_os_error(err: &Error) {
    if let Some(raw_os_err) = err.raw_os_error() {
        println!("raw OS error: {raw_os_err:?}");
    } else {
        println!("Not an OS error");
    }
}

fn main() {
    // Will print "raw OS error: ...".
    print_os_error(&Error::last_os_error());
    // Will print "Not an OS error".
    print_os_error(&Error::new(ErrorKind::Other, "oh no!"));
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L319).
