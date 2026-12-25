# `String`: `drain`

```rust
pub fn drain<R>(&mut self, range: R) -> Drain<'_>
where
    R: RangeBounds<usize>,
```

`impl String`. Stable since 1.6.0.

Removes the specified range from the string in bulk, returning all
removed characters as an iterator.

The returned iterator keeps a mutable borrow on the string to optimize
its implementation.

## Panics

Panics if the range has `start_bound > end_bound`, or, if the range is
bounded on either end and does not lie on a [`char`](../../../../core/primitive-types/char-type/char-type.md) boundary.

## Leaking

If the returned iterator goes out of scope without being dropped (due to
[`core::mem::forget`](../../../../core/mem/forget-and-forget-unsized.md), for example), the string may still contain a copy
of any drained characters, or may have lost characters arbitrarily,
including characters outside the range.

## Examples

```rust
let mut s = String::from("α is alpha, β is beta");
let beta_offset = s.find('β').unwrap_or(s.len());

// Remove the range up until the β from the string
let t: String = s.drain(..beta_offset).collect();
assert_eq!(t, "α is alpha, ");
assert_eq!(s, "β is beta");

// A full range clears the string, like `clear()` does
s.drain(..);
assert_eq!(s, "");
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2022).
