# `Iterator`: `partition`

```rust
fn partition<B, F>(self, f: F) -> (B, B)
where
    Self: Sized,
    B: Default + Extend<Self::Item>,
    F: FnMut(&Self::Item) -> bool,
```

Provided. Stable since 1.0.0.

Consumes an iterator, creating two collections from it.

The predicate passed to `partition()` can return `true`, or `false`.
`partition()` returns a pair, all of the elements for which it returned
`true`, and all of the elements for which it returned `false`.

See also [`is_partitioned()`](partition-in-place-and-is-partitioned.md#is_partitioned) and [`partition_in_place()`](partition-in-place-and-is-partitioned.md#partition_in_place).

## Examples

```rust
let a = [1, 2, 3];

let (even, odd): (Vec<_>, Vec<_>) = a
    .into_iter()
    .partition(|n| n % 2 == 0);

assert_eq!(even, [2]);
assert_eq!(odd, [1, 3]);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2267).
