# `ExactSizeIterator`: `len`

```rust
fn len(&self) -> usize
```

Provided. Stable since 1.0.0.

Returns the exact remaining length of the iterator.

The implementation ensures that the iterator will return exactly `len()`
more times a [`Some(T)`](../../option/option-enum/option-enum.md) value, before returning [`None`](../../option/option-enum/option-enum.md).
This method has a default implementation, so you usually should not
implement it directly. However, if you can provide a more efficient
implementation, you can do so. See the [trait-level](exact-size-iterator-trait.md) docs for an
example.

This function has the same safety guarantees as the
[`Iterator::size_hint`](../iterator-trait/advancing/size-hint.md) function.

## Examples

Basic usage:

```rust
// a finite range knows exactly how many times it will iterate
let mut range = 0..5;

assert_eq!(5, range.len());
let _ = range.next();
assert_eq!(4, range.len());
```

Source: [`exact_size.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/exact_size.rs#L116).
