# `std::collections::BTreeMap` struct and its module

## `std::collections::btree_map::BTreeMap` struct

```rust
pub struct BTreeMap<K, V, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_map::BTreeMap`, also `std::collections::BTreeMap`, `alloc::collections::btree_map::BTreeMap`, `alloc::collections::BTreeMap`.

Stable since 1.0.0.

An ordered map based on a [B-Tree](https://en.wikipedia.org/wiki/B-tree).

Given a key type with a [total order](https://en.wikipedia.org/wiki/Total_order), an ordered map stores its entries in key order.
That means that keys must be of a type that implements the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) trait,
such that two keys can always be compared to determine their [`Ordering`](../../../../core/cmp/ordering-enum/ordering-enum.md).
Examples of keys with a total order are strings with lexicographical order,
and numbers with their natural order.

Iterators obtained from functions such as [`BTreeMap::iter`](iter-iter-mut-and-into-iterator.md#iter), [`BTreeMap::into_iter`](iter-iter-mut-and-into-iterator.md), [`BTreeMap::values`](values-values-mut-and-into-values.md#values), or
[`BTreeMap::keys`](keys-and-into-keys.md#keys) produce their items in key order, and take worst-case logarithmic and
amortized constant time per item returned.

It is a logic error for a key to be modified in such a way that the key's ordering relative to
any other key, as determined by the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) trait, changes while it is in the map. This is
normally only possible through [`Cell`](../../../../core/cell/cell-struct/cell-struct.md), [`RefCell`](../../../../core/cell/ref-cell-struct/ref-cell-struct.md), global state, I/O, or unsafe code.
The behavior resulting from such a logic error is not specified, but will be encapsulated to the
`BTreeMap` that observed the logic error and not result in undefined behavior. This could
include panics, incorrect results, aborts, memory leaks, and non-termination.

## `std::collections::btree_map` module

Module `std::collections::btree_map`, also `alloc::collections::btree_map`. Stable since 1.0.0.

An ordered map based on a [B-Tree](https://en.wikipedia.org/wiki/B-tree).

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L189), [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/mod.rs).
