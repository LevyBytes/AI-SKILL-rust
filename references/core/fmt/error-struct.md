# `std::fmt::Error` struct

```rust
pub struct Error;
```

`std::fmt::Error`, also `core::fmt::Error`. Stable since 1.0.0.

The error type which is returned from formatting a message into a stream.

This type does not support transmission of an error other than that an error
occurred. This is because, despite the existence of this error,
string formatting is considered an infallible operation.
`fmt()` implementors should not return this `Error` unless they received it from their
[`Formatter`](formatter-struct/formatter-struct.md). The only time your code should create a new instance of this
error is when implementing `fmt::Write`, in order to cancel the formatting operation when
writing to the underlying stream fails.

Any extra information must be arranged to be transmitted through some other means,
such as storing it in a field to be consulted after the formatting operation has been
cancelled. (For example, this is how [`std::io::Write::write_fmt()`](../io/write-trait/write-fmt.md) propagates IO errors
during writing.)

This type, `fmt::Error`, should not be
confused with [`std::io::Error`](../io/error-struct/error-struct.md) or [`std::error::Error`](../error/error-trait/error-trait.md), which you may also
have in scope.

## Examples

```rust
use std::fmt::{self, write};

let mut output = String::new();
if let Err(fmt::Error) = write(&mut output, format_args!("Hello {}!", "world")) {
    panic!("An error occurred");
}
```

## Trait implementations

```rust
impl Error for Error
impl Copy for Error
impl Clone for Error
impl Debug for Error
impl Default for Error
impl Eq for Error
impl Hash for Error
impl Ord for Error
impl StructuralPartialEq for Error
impl PartialEq for Error
impl PartialOrd for Error
impl Display for Error
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L111).
