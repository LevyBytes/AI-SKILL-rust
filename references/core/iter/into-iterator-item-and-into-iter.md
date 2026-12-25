# `IntoIterator`: `Item`, `IntoIter` and `into_iter`

## `Item`

```rust
type Item
```

Required. Stable since 1.0.0; const is nightly-only: `const_iter`.

The type of the elements being iterated over.

## `IntoIter`

```rust
type IntoIter: Iterator<Item = Self::Item>
```

Required. Stable since 1.0.0; const is nightly-only: `const_iter`.

Which kind of iterator are we turning this into?

## `into_iter`

```rust
fn into_iter(self) -> Self::IntoIter
```

Required. Stable since 1.0.0; const is nightly-only: `const_iter`.

Creates an iterator from a value.

See the [module-level documentation](iter-module-and-organization.md) for more.

### Examples

```rust
let v = [1, 2, 3];
let mut iter = v.into_iter();

assert_eq!(Some(1), iter.next());
assert_eq!(Some(2), iter.next());
assert_eq!(Some(3), iter.next());
assert_eq!(None, iter.next());
```

Source: [`collect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/collect.rs#L287).
