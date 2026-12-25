# `Iterator`: `next`

```rust
fn next(&mut self) -> Option<Self::Item>
```

Required. Stable since 1.0.0; const is nightly-only: `const_iter`.

Advances the iterator and returns the next value.

Returns [`None`](../../../option/option-enum/option-enum.md) when iteration is finished. Individual iterator
implementations may choose to resume iteration, and so calling `next()`
again may or may not eventually start returning [`Some(Item)`](../../../option/option-enum/option-enum.md) again at some
point.

## Examples

```rust
let a = [1, 2, 3];

let mut iter = a.into_iter();

// A call to next() returns the next value...
assert_eq!(Some(1), iter.next());
assert_eq!(Some(2), iter.next());
assert_eq!(Some(3), iter.next());

// ... and then None once it's over.
assert_eq!(None, iter.next());

// More calls may or may not return `None`. Here, they always will.
assert_eq!(None, iter.next());
assert_eq!(None, iter.next());
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L78).
