# `str`: `split_ascii_whitespace`

```rust
#[must_use = "this returns the split string as an iterator, without modifying the original"]
pub fn split_ascii_whitespace(&self) -> SplitAsciiWhitespace<'_>
```

`impl str`. Stable since 1.34.0.

Splits a string slice by ASCII whitespace.

The iterator returned will return string slices that are sub-slices of
the original string slice, separated by any amount of ASCII whitespace.

This uses the same definition as [`char::is_ascii_whitespace`](../../char-type/ascii/is-ascii-whitespace.md).
To split by Unicode `Whitespace` instead, use [`split_whitespace`](split-whitespace.md).
Note that because of this difference in definition, even if `s.is_ascii()`
is `true`, `s.split_ascii_whitespace()` behavior will differ from `s.split_whitespace()`
if `s` contains U+000B VERTICAL TAB.

## Examples

Basic usage:

```rust
let mut iter = "A few words".split_ascii_whitespace();

assert_eq!(Some("A"), iter.next());
assert_eq!(Some("few"), iter.next());
assert_eq!(Some("words"), iter.next());

assert_eq!(None, iter.next());
```

Various kinds of ASCII whitespace are considered
(see [`char::is_ascii_whitespace`](../../char-type/ascii/is-ascii-whitespace.md)):

```rust
let mut iter = " Mary   had\ta little  \n\t lamb".split_ascii_whitespace();
assert_eq!(Some("Mary"), iter.next());
assert_eq!(Some("had"), iter.next());
assert_eq!(Some("a"), iter.next());
assert_eq!(Some("little"), iter.next());
assert_eq!(Some("lamb"), iter.next());

assert_eq!(None, iter.next());
```

If the string is empty or all ASCII whitespace, the iterator yields no string slices:

```rust
assert_eq!("".split_ascii_whitespace().next(), None);
assert_eq!("   ".split_ascii_whitespace().next(), None);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1264).
