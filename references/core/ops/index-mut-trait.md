# `std::ops::IndexMut` trait

```rust
pub trait IndexMut<Idx: ?Sized>: Index<Idx>
```

`std::ops::IndexMut`, also `core::ops::IndexMut`. Stable since 1.0.0; const is nightly-only: `const_index`.

Used for indexing operations (`container[index]`) in mutable contexts.

`container[index]` is actually syntactic sugar for
`*container.index_mut(index)`, but only when used as a mutable value. If
an immutable value is requested, the [`Index`](index-trait.md#index) trait is used instead. This
allows nice things such as `v[index] = value`.

## Examples

A very simple implementation of a `Balance` struct that has two sides, where
each can be indexed mutably and immutably.

The full example is in [index-mut-trait-example.rs](../../../assets/core/index-mut-trait-example.rs), 55 lines.

## `index_mut`

```rust
fn index_mut(&mut self, index: Idx) -> &mut Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_index`.

Performs the mutable indexing (`container[index]`) operation.

### Panics

May panic if the index is out of bounds.

Source: [`index.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/index.rs#L170).
