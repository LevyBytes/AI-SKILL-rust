# `io::Error`: recovering the payload with `into_inner` and `downcast`

## `into_inner`

```rust
pub fn into_inner(self) -> Option<Box<dyn Error + Send + Sync>>
```

`impl Error`. Stable since 1.3.0.

Consumes the `Error`, returning its inner error (if any).

If this [`Error`](../../core/io/error-struct/error-struct.md) was constructed via [`new`](error-new-and-error-other.md#new) or [`other`](error-new-and-error-other.md#other),
then this function will return [`Some`](../../core/option/option-enum/option-enum.md),
otherwise it will return [`None`](../../core/option/option-enum/option-enum.md).

### Examples

```rust
use std::io::{Error, ErrorKind};

fn print_error(err: Error) {
    if let Some(inner_err) = err.into_inner() {
        println!("Inner error: {inner_err}");
    } else {
        println!("No inner error");
    }
}

fn main() {
    // Will print "No inner error".
    print_error(Error::last_os_error());
    // Will print "Inner error: ...".
    print_error(Error::new(ErrorKind::Other, "oh no!"));
}
```

## `downcast`

```rust
pub fn downcast<E>(self) -> Result<E, Self>
where
    E: Error + Send + Sync + 'static
```

`impl Error`. Stable since 1.79.0.

Attempts to downcast the custom boxed error to `E`.

If this [`Error`](../../core/io/error-struct/error-struct.md) contains a custom boxed error,
then it would attempt downcasting on the boxed error,
otherwise it will return [`Err`](../../core/result/result-enum/result-enum.md).

If the custom boxed error has the same type as `E`, it will return [`Ok`](../../core/result/result-enum/result-enum.md),
otherwise it will also return [`Err`](../../core/result/result-enum/result-enum.md).

This method is meant to be a convenience routine for calling
`Box<dyn Error + Sync + Send>::downcast` on the custom boxed error, returned by
[`Error::into_inner`](#into_inner).

### Examples

The full example is in [error-into-inner-and-downcast-example.rs](../../../assets/alloc/error-into-inner-and-downcast-example.rs), 51 lines.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/error.rs#L116).
