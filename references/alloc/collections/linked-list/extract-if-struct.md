# `std::collections::linked_list::ExtractIf` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed; use `extract_if().for_each(drop)` to remove and discard elements"]
pub struct ExtractIf<'a, T: 'a, F: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::linked_list::ExtractIf`, also `alloc::collections::linked_list::ExtractIf`. Stable since 1.87.0.

This `struct` is created by the [`extract_if`](linked-list-struct/extract-if.md) method on [`LinkedList`](linked-list-struct/linked-list-struct.md).

## Trait implementations

```rust
impl<T, F, A: Allocator> Iterator for ExtractIf<'_, T, F, A> where F: FnMut(&mut T) -> bool
impl<T, F, A> Debug for ExtractIf<'_, T, F, A> where T: Debug, A: Allocator
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1999).
