# `tuple`: `Extend` for a tuple of collections

```rust
impl<T, ExtendT> Extend<(T₁, T₂, …, Tₙ)> for (ExtendT₁, ExtendT₂, …, ExtendTₙ) where ExtendT: Extend<T> {
    fn extend<I: IntoIterator<Item = (T,)>>(&mut self, iter: I);
}
```

Stable since 1.56.0.

This trait is implemented for tuples up to twelve items long. The `impl`s for
1- and 3- through 12-ary tuples were stabilized after 2-tuples, in 1.85.0.

## `extend`

Allows to `extend` a tuple of collections that also implement `Extend`.

See also: [`Iterator::unzip`](../../iter/iterator-trait/collecting/unzip.md)

### Examples

```rust
// Example given for a 2-tuple, but 1- through 12-tuples are supported
let mut tuple = (vec![0], vec![1]);
tuple.extend([(2, 3), (4, 5), (6, 7)]);
assert_eq!(tuple.0, [0, 2, 4, 6]);
assert_eq!(tuple.1, [1, 3, 5, 7]);

// also allows for arbitrarily nested tuples as elements
let mut nested_tuple = (vec![1], (vec![2], vec![3]));
nested_tuple.extend([(4, (5, 6)), (7, (8, 9))]);

let (a, (b, c)) = nested_tuple;
assert_eq!(a, [1, 4, 7]);
assert_eq!(b, [2, 5, 8]);
assert_eq!(c, [3, 6, 9]);
```

Source: [`collect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/collect.rs#L465).
