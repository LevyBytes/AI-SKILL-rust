# `Iterator`: `flat_map`

```rust
fn flat_map<U, F>(self, f: F) -> FlatMap<Self, U, F>
where
    Self: Sized,
    U: IntoIterator,
    F: FnMut(Self::Item) -> U,
```

Provided. Stable since 1.0.0.

Creates an iterator that works like map, but flattens nested structure.

The [`map`](map.md) adapter is very useful, but only when the closure
argument produces values. If it produces an iterator instead, there's
an extra layer of indirection. `flat_map()` will remove this extra layer
on its own.

You can think of `flat_map(f)` as the semantic equivalent
of [`map`](map.md)ping, and then [`flatten`](flatten.md)ing as in `map(f).flatten()`.

Another way of thinking about `flat_map()`: [`map`](map.md)'s closure returns
one item for each element, and `flat_map()`'s closure returns an
iterator for each element.

## Examples

```rust
let words = ["alpha", "beta", "gamma"];

// chars() returns an iterator
let merged: String = words.iter()
                          .flat_map(|s| s.chars())
                          .collect();
assert_eq!(merged, "alphabetagamma");
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1533).
