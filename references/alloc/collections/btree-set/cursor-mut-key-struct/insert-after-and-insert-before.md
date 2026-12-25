# `std::collections::btree_set::CursorMutKey`: inserting with `insert_after`, `insert_before`, `insert_after_unchecked` and `insert_before_unchecked`

## `insert_after_unchecked`

```rust
pub unsafe fn insert_after_unchecked(&mut self, value: T)
```

`impl<'a, T: Ord, A: AllocatorClone> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Inserts a new element into the set in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap before the
newly inserted element.

### Safety

You must ensure that the `BTreeSet` invariants are maintained.
Specifically:

* The key of the newly inserted element must be unique in the tree.
* All elements in the tree must remain in sorted order.

## `insert_before_unchecked`

```rust
pub unsafe fn insert_before_unchecked(&mut self, value: T)
```

`impl<'a, T: Ord, A: AllocatorClone> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Inserts a new element into the set in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap after the
newly inserted element.

### Safety

You must ensure that the `BTreeSet` invariants are maintained.
Specifically:

* The newly inserted element must be unique in the tree.
* All elements in the tree must remain in sorted order.

## `insert_after`

```rust
pub fn insert_after(&mut self, value: T) -> Result<(), UnorderedKeyError>
```

`impl<'a, T: Ord, A: AllocatorClone> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Inserts a new element into the set in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap before the
newly inserted element.

If the inserted element is not greater than the element before the
cursor (if any), or if it not less than the element after the cursor (if
any), then an [`UnorderedKeyError`](../../btree-map/unordered-key-error-struct.md) is returned since this would
invalidate the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) invariant between the elements of the set.

## `insert_before`

```rust
pub fn insert_before(&mut self, value: T) -> Result<(), UnorderedKeyError>
```

`impl<'a, T: Ord, A: AllocatorClone> CursorMutKey<'a, T, A>`. Nightly-only: `btree_cursors`.

Inserts a new element into the set in the gap that the
cursor is currently pointing to.

After the insertion the cursor will be pointing at the gap after the
newly inserted element.

If the inserted element is not greater than the element before the
cursor (if any), or if it not less than the element after the cursor (if
any), then an [`UnorderedKeyError`](../../btree-map/unordered-key-error-struct.md) is returned since this would
invalidate the [`Ord`](../../../../core/cmp/ord-trait/ord-trait-and-corollaries.md) invariant between the elements of the set.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L2465).
