# `[u8]`: `split_ascii_whitespace`

```rust
#[must_use = "this returns the split byte slice as an iterator, without modifying the original"]
pub fn split_ascii_whitespace(&self) -> SplitAsciiWhitespace<'_>
```

`impl [u8]`. Nightly-only: `u8_split_ascii_whitespace`.

Splits a byte slice by ASCII whitespace.

The returned iterator yields byte slices that are subslices of the
original byte slice, separated by any amount of ASCII whitespace.

This uses the same definition as [`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md).

## Examples

Basic usage:

```rust
#![feature(u8_split_ascii_whitespace)]

let mut iter = b"A few words".split_ascii_whitespace();

assert_eq!(Some(&b"A"[..]), iter.next());
assert_eq!(Some(&b"few"[..]), iter.next());
assert_eq!(Some(&b"words"[..]), iter.next());

assert_eq!(None, iter.next());
```

Various kinds of ASCII whitespace are considered
(see [`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md)):

```rust
#![feature(u8_split_ascii_whitespace)]

let mut iter = b" Mary   had\ta little  \n\t lamb".split_ascii_whitespace();

assert_eq!(Some(&b"Mary"[..]), iter.next());
assert_eq!(Some(&b"had"[..]), iter.next());
assert_eq!(Some(&b"a"[..]), iter.next());
assert_eq!(Some(&b"little"[..]), iter.next());
assert_eq!(Some(&b"lamb"[..]), iter.next());

assert_eq!(None, iter.next());
```

If the byte slice is empty or contains only ASCII whitespace, the iterator
yields no byte slices:

```rust
#![feature(u8_split_ascii_whitespace)]

assert_eq!(b"".split_ascii_whitespace().next(), None);
assert_eq!(b"   ".split_ascii_whitespace().next(), None);
```

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L376).
