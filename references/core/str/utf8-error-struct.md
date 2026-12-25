# `std::str::Utf8Error` struct, with a lossy decoder as example

`std::str::Utf8Error`, also `core::str::Utf8Error`.

```rust
pub struct Utf8Error { /* private fields */ }
```

Stable since 1.0.0.

Errors which can occur when attempting to interpret a sequence of [`u8`](../primitive-types/integer-types/unsigned-types.md)
as a string.

As such, the `from_utf8` family of functions and methods for both [`String`](../../alloc/string/string-struct/construction/from-utf8-and-from-utf8-unchecked.md#from_utf8)s
and [`&str`](from-utf8-function.md)s make use of this error, for example.

## Examples

This error type’s methods can be used to create functionality
similar to `String::from_utf8_lossy` without allocating heap memory:

```rust
fn from_utf8_lossy<F>(mut input: &[u8], mut push: F) where F: FnMut(&str) {
    loop {
        match std::str::from_utf8(input) {
            Ok(valid) => {
                push(valid);
                break
            }
            Err(error) => {
                let (valid, after_valid) = input.split_at(error.valid_up_to());
                unsafe {
                    push(std::str::from_utf8_unchecked(valid))
                }
                push("\u{FFFD}");

                if let Some(invalid_sequence_length) = error.error_len() {
                    input = &after_valid[invalid_sequence_length..]
                } else {
                    break
                }
            }
        }
    }
}
```

## Trait implementations

```rust
impl Copy for Utf8Error
impl Eq for Utf8Error
impl StructuralPartialEq for Utf8Error
impl PartialEq for Utf8Error
impl Clone for Utf8Error
impl Debug for Utf8Error
impl Display for Utf8Error
impl Error for Utf8Error
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/error.rs#L47).
