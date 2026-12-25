# `String`: `into_chars`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_chars(self) -> IntoChars
```

`impl String`. Nightly-only: `string_into_chars`.

Converts a `String` into an iterator over the [`char`](../../../../core/primitive-types/char-type/char-type.md)s of the string.

As a string consists of valid UTF-8, we can iterate through a string
by [`char`](../../../../core/primitive-types/char-type/char-type.md). This method returns such an iterator.

It's important to remember that [`char`](../../../../core/primitive-types/char-type/char-type.md) represents a Unicode Scalar
Value, and might not match your idea of what a 'character' is. Iteration
over grapheme clusters may be what you actually want. That functionality
is not provided by Rust's standard library, check crates.io instead.

## Examples

Basic usage:

```rust
#![feature(string_into_chars)]

let word = String::from("goodbye");

let mut chars = word.into_chars();

assert_eq!(Some('g'), chars.next());
assert_eq!(Some('o'), chars.next());
assert_eq!(Some('o'), chars.next());
assert_eq!(Some('d'), chars.next());
assert_eq!(Some('b'), chars.next());
assert_eq!(Some('y'), chars.next());
assert_eq!(Some('e'), chars.next());

assert_eq!(None, chars.next());
```

Remember, [`char`](../../../../core/primitive-types/char-type/char-type.md)s might not match your intuition about characters:

```rust
#![feature(string_into_chars)]

let y = String::from("y̆");

let mut chars = y.into_chars();

assert_eq!(Some('y'), chars.next()); // not 'y̆'
assert_eq!(Some('\u{0306}'), chars.next());

assert_eq!(None, chars.next());
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2096).
