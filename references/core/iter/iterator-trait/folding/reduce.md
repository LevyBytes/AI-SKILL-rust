# `Iterator`: `reduce`

```rust
fn reduce<F>(self, f: F) -> Option<Self::Item>
where
    Self: Sized,
    F: FnMut(Self::Item, Self::Item) -> Self::Item,
```

Provided. Stable since 1.51.0; const is nightly-only: `const_iter`.

Reduces the elements to a single one, by repeatedly applying a reducing
operation.

If the iterator is empty, returns [`None`](../../../option/option-enum/option-enum.md); otherwise, returns the
result of the reduction.

The reducing function is a closure with two arguments: an 'accumulator', and an element.
For iterators with at least one element, this is the same as [`fold()`](fold-and-note-to-implementors.md)
with the first element of the iterator as the initial accumulator value, folding
every subsequent element into it.

## Example

```rust
let reduced: i32 = (1..10).reduce(|acc, e| acc + e).unwrap_or(0);
assert_eq!(reduced, 45);

// Which is equivalent to doing it with `fold`:
let folded: i32 = (1..10).fold(0, |acc, e| acc + e);
assert_eq!(reduced, folded);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2697).
