# `std::collections::binary_heap::IntoIterSorted` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct IntoIterSorted<T, A: Allocator = Global> { /* private fields */ }
```

`std::collections::binary_heap::IntoIterSorted`, also `alloc::collections::binary_heap::IntoIterSorted`. Nightly-only: `binary_heap_into_iter_sorted`.

## `allocator`

```rust
pub fn allocator(&self) -> &A
```

`impl<T, A: Allocator> IntoIterSorted<T, A>`. Nightly-only: `allocator_ext`.

Returns a reference to the underlying allocator.

## Trait implementations

```rust
impl<T: Clone, A: Clone + Allocator> Clone for IntoIterSorted<T, A>
impl<T: Debug, A: Debug + Allocator> Debug for IntoIterSorted<T, A>
impl<T: Ord, A: Allocator> Iterator for IntoIterSorted<T, A>
impl<T: Ord, A: Allocator> ExactSizeIterator for IntoIterSorted<T, A>
impl<T: Ord, A: Allocator> FusedIterator for IntoIterSorted<T, A>
impl<T: Ord, A: Allocator> TrustedLen for IntoIterSorted<T, A>
```

Source: [`binary_heap`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/binary_heap/mod.rs#L1799).
