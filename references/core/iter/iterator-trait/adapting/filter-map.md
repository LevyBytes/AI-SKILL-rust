# `Iterator`: `filter_map`

```rust
fn filter_map<B, F>(self, f: F) -> FilterMap<Self, F>
where
    Self: Sized,
    F: FnMut(Self::Item) -> Option<B>,
```

Provided. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator that both filters and maps.

The returned iterator yields only the `value`s for which the supplied
closure returns `Some(value)`.

`filter_map` can be used to make chains of [`filter`](filter.md) and [`map`](map.md) more
concise. The example below shows how a `map().filter().map()` can be
shortened to a single call to `filter_map`.

## Examples

Basic usage:

```rust
let a = ["1", "two", "NaN", "four", "5"];

let mut iter = a.iter().filter_map(|s| s.parse().ok());

assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(5));
assert_eq!(iter.next(), None);
```

Here's the same example, but with [`filter`](filter.md) and [`map`](map.md):

```rust
let a = ["1", "two", "NaN", "four", "5"];
let mut iter = a.iter().map(|s| s.parse()).filter(|s| s.is_ok()).map(|s| s.unwrap());
assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(5));
assert_eq!(iter.next(), None);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L997).
