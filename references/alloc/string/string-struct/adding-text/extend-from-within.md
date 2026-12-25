# `String`: `extend_from_within`

```rust
pub fn extend_from_within<R>(&mut self, src: R)
where
    R: RangeBounds<usize>,
```

`impl String`. Stable since 1.87.0.

Copies elements from `src` range to the end of the string.

## Panics

Panics if the range has `start_bound > end_bound`, if the range is
bounded on either end and does not lie on a [`char`](../../../../core/primitive-types/char-type/char-type.md) boundary, or if the
new capacity exceeds `isize::MAX` bytes.

## Examples

```rust
let mut string = String::from("abcde");

string.extend_from_within(2..);
assert_eq!(string, "abcdecde");

string.extend_from_within(..2);
assert_eq!(string, "abcdecdeab");

string.extend_from_within(4..8);
assert_eq!(string, "abcdecdeabecde");
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1186).
