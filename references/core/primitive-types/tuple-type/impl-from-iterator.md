# `tuple`: `FromIterator` for a tuple of collections

```rust
impl<T, ExtendT> FromIterator<(T₁, T₂, …, Tₙ)> for (ExtendT₁, ExtendT₂, …, ExtendTₙ) where ExtendT: Default + Extend<T>
```

Stable since 1.79.0.

This implementation turns an iterator of tuples into a tuple of types which implement
[`Default`](../../default-trait/default-trait.md) and [`Extend`](../../iter/extend-trait.md#extend).

This is similar to [`Iterator::unzip`](../../iter/iterator-trait/collecting/unzip.md), but is also composable with other [`FromIterator`](../../iter/from-iterator-trait.md)
implementations:

```rust
# fn main() -> Result<(), core::num::ParseIntError> {
let string = "1,2,123,4";

// Example given for a 2-tuple, but 1- through 12-tuples are supported
let (numbers, lengths): (Vec<_>, Vec<_>) = string
    .split(',')
    .map(|s| s.parse().map(|n: u32| (n, s.len())))
    .collect::<Result<_, _>>()?;

assert_eq!(numbers, [1, 2, 123, 4]);
assert_eq!(lengths, [1, 1, 3, 1]);
# Ok(()) }
```

Source: [`collect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/collect.rs#L530).
