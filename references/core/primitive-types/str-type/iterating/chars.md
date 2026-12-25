# `str`: `chars`

```rust
pub fn chars(&self) -> Chars<'_>
```

`impl str`. Stable since 1.0.0.

Returns an iterator over the [`char`](../../char-type/char-type.md)s of a string slice.

As a string slice consists of valid UTF-8, we can iterate through a
string slice by [`char`](../../char-type/char-type.md). This method returns such an iterator.

It's important to remember that [`char`](../../char-type/char-type.md) represents a Unicode Scalar
Value, and might not match your idea of what a 'character' is. Iteration
over grapheme clusters may be what you actually want. This functionality
is not provided by Rust's standard library, check crates.io instead.

## Examples

Basic usage:

```rust
let word = "goodbye";

let count = word.chars().count();
assert_eq!(7, count);

let mut chars = word.chars();

assert_eq!(Some('g'), chars.next());
assert_eq!(Some('o'), chars.next());
assert_eq!(Some('o'), chars.next());
assert_eq!(Some('d'), chars.next());
assert_eq!(Some('b'), chars.next());
assert_eq!(Some('y'), chars.next());
assert_eq!(Some('e'), chars.next());

assert_eq!(None, chars.next());
```

Remember, [`char`](../../char-type/char-type.md)s might not match your intuition about characters:

```rust
let y = "y̆";

let mut chars = y.chars();

assert_eq!(Some('y'), chars.next()); // not 'y̆'
assert_eq!(Some('\u{0306}'), chars.next());

assert_eq!(None, chars.next());
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1078).
