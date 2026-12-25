# `std::collections::btree_map::UnorderedKeyError` struct

```rust
pub struct UnorderedKeyError {}
```

`std::collections::btree_map::UnorderedKeyError`, also `std::collections::btree_set::UnorderedKeyError`, `alloc::collections::btree_map::UnorderedKeyError`, `alloc::collections::btree_set::UnorderedKeyError`. Nightly-only: `btree_cursors`.

Error type returned by [`CursorMut::insert_before`](cursor-mut-struct/insert-after-and-insert-before.md#insert_before) and
[`CursorMut::insert_after`](cursor-mut-struct/insert-after-and-insert-before.md#insert_after) if the key being inserted is not properly
ordered with regards to adjacent keys.

## Trait implementations

```rust
impl Clone for UnorderedKeyError
impl StructuralPartialEq for UnorderedKeyError
impl PartialEq for UnorderedKeyError
impl Eq for UnorderedKeyError
impl Debug for UnorderedKeyError
impl Display for UnorderedKeyError
impl Error for UnorderedKeyError
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L3734).
