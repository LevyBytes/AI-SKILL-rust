# `Iterator`: `last`

```rust
fn last(self) -> Option<Self::Item>
where
    Self: Sized,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Consumes the iterator, returning the last element.

This method will evaluate the iterator until it returns [`None`](../../../option/option-enum/option-enum.md). While
doing so, it keeps track of the current element. After [`None`](../../../option/option-enum/option-enum.md) is
returned, `last()` will then return the last element it saw.

## Panics

This function might panic if the iterator is infinite.

## Examples

```rust
let a = [1, 2, 3];
assert_eq!(a.into_iter().last(), Some(3));

let a = [1, 2, 3, 4, 5];
assert_eq!(a.into_iter().last(), Some(5));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L257).
