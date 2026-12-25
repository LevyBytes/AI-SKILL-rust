# `Iterator`: `array_chunks`

```rust
fn array_chunks<const N: usize>(self) -> ArrayChunks<Self, N>
where
    Self: Sized,
```

Provided. Nightly-only: `iter_array_chunks`; const is nightly-only: `const_iter`.

Returns an iterator over `N` elements of the iterator at a time.

The chunks do not overlap. If `N` does not divide the length of the
iterator, then the last up to `N-1` elements will be omitted and can be
retrieved from the [`.into_remainder()`](../../adapter-types/array-chunks-struct.md#into_remainder)
function of the iterator.

## Panics

Panics if `N` is zero.

## Examples

Basic usage:

```rust
#![feature(iter_array_chunks)]

let mut iter = "lorem".chars().array_chunks();
assert_eq!(iter.next(), Some(['l', 'o']));
assert_eq!(iter.next(), Some(['r', 'e']));
assert_eq!(iter.next(), None);
assert_eq!(iter.into_remainder().as_slice(), &['m']);
```

```rust
#![feature(iter_array_chunks)]

let data = [1, 1, 2, -2, 6, 0, 3, 1];
//          ^-----^  ^------^
for [x, y, z] in data.iter().array_chunks() {
    assert_eq!(x + y + z, 4);
}
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L3639).
