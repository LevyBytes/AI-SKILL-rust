# `std::slice::EscapeAscii` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct EscapeAscii<'a> { /* private fields */ }
```

`std::slice::EscapeAscii`, also `core::slice::EscapeAscii`. Stable since 1.60.0.

An iterator over the escaped version of a byte slice.

This `struct` is created by the [`slice::escape_ascii`](../primitive-types/slice-type/ascii-and-utf8/escape-ascii.md) method. See its
documentation for more information.

## Trait implementations

```rust
impl<'a> Clone for EscapeAscii<'a>
impl<'a> Iterator for EscapeAscii<'a>
impl<'a> DoubleEndedIterator for EscapeAscii<'a>
impl<'a> FusedIterator for EscapeAscii<'a>
impl<'a> Display for EscapeAscii<'a>
impl<'a> Debug for EscapeAscii<'a>
```

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L473).
