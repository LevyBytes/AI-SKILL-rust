# `std::collections::btree_map::CursorMutKey`: inserting with `insert_after`, `insert_before`, `insert_after_unchecked` and `insert_before_unchecked`

## `insert_after_unchecked`

```rust
pub unsafe fn insert_after_unchecked(&mut self, key: K, value: V)
```

`impl<'a, K: Ord, V, A: AllocatorClone> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Inserts a new key-value pair into the map in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap before the
newly inserted element.

### Safety

You must ensure that the `BTreeMap` invariants are maintained.
Specifically:

* The key of the newly inserted element must be unique in the tree.
* All keys in the tree must remain in sorted order.

## `insert_before_unchecked`

```rust
pub unsafe fn insert_before_unchecked(&mut self, key: K, value: V)
```

`impl<'a, K: Ord, V, A: AllocatorClone> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Inserts a new key-value pair into the map in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap after the
newly inserted element.

### Safety

You must ensure that the `BTreeMap` invariants are maintained.
Specifically:

* The key of the newly inserted element must be unique in the tree.
* All keys in the tree must remain in sorted order.

## `insert_after`

```rust
pub fn insert_after(&mut self, key: K, value: V) -> Result<(), UnorderedKeyError>
```

`impl<'a, K: Ord, V, A: AllocatorClone> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Inserts a new key-value pair into the map in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap before the
newly inserted element.

If the inserted key is not greater than the key before the cursor
(if any), or if it not less than the key after the cursor (if any),
then an [`UnorderedKeyError`](../unordered-key-error-struct.md) is returned since this would
invalidate the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) invariant between the keys of the map.

## `insert_before`

```rust
pub fn insert_before(&mut self, key: K, value: V) -> Result<(), UnorderedKeyError>
```

`impl<'a, K: Ord, V, A: AllocatorClone> CursorMutKey<'a, K, V, A>`. Nightly-only: `btree_cursors`.

Inserts a new key-value pair into the map in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap after the
newly inserted element.

If the inserted key is not greater than the key before the cursor
(if any), or if it not less than the key after the cursor (if any),
then an [`UnorderedKeyError`](../unordered-key-error-struct.md) is returned since this would
invalidate the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) invariant between the keys of the map.

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3449).
