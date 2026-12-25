# `std::io::Error`: `get_ref` and `get_mut`

## `get_ref`

```rust
#[must_use]
pub fn get_ref(&self) -> Option<&(dyn Error + Send + Sync + 'static)>
```

`impl Error`. Stable since 1.3.0.

Returns a reference to the inner error wrapped by this error (if any).

If this [`Error`](error-struct.md) was constructed via [`new`](../../../alloc/io/error-new-and-error-other.md#new) then this function will
return [`Some`](../../option/option-enum/option-enum.md), otherwise it will return [`None`](../../option/option-enum/option-enum.md).

### Examples

```rust
use std::io::{Error, ErrorKind};

fn print_error(err: &Error) {
    if let Some(inner_err) = err.get_ref() {
        println!("Inner error: {inner_err:?}");
    } else {
        println!("No inner error");
    }
}

fn main() {
    // Will print "No inner error".
    print_error(&Error::last_os_error());
    // Will print "Inner error: ...".
    print_error(&Error::new(ErrorKind::Other, "oh no!"));
}
```

## `get_mut`

```rust
#[must_use]
pub fn get_mut(&mut self) -> Option<&mut (dyn Error + Send + Sync + 'static)>
```

`impl Error`. Stable since 1.3.0.

Returns a mutable reference to the inner error wrapped by this error
(if any).

If this [`Error`](error-struct.md) was constructed via [`new`](../../../alloc/io/error-new-and-error-other.md#new) then this function will
return [`Some`](../../option/option-enum/option-enum.md), otherwise it will return [`None`](../../option/option-enum/option-enum.md).

### Examples

The full example is in [get-ref-and-get-mut-example.rs](../../../../assets/core/get-ref-and-get-mut-example.rs), 50 lines.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L358).
