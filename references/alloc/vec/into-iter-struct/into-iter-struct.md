# `std::vec::IntoIter` struct

`std::vec::IntoIter`, also `alloc::vec::IntoIter`.

```rust
pub struct IntoIter<T, A: Allocator = Global> { /* private fields */ }
```

Stable since 1.0.0.

An iterator that moves out of a vector.

This `struct` is created by the `into_iter` method on [`Vec`](../vec-struct/vec-struct.md)
(provided by the [`IntoIterator`](../../../core/iter/into-iterator-trait.md) trait).

## Example

```rust
let v = vec![0, 1, 2];
let iter: std::vec::IntoIter<_> = v.into_iter();
```

## Trait implementations

```rust
impl<T: UnwindSafe, A: Allocator + UnwindSafe> UnwindSafe for IntoIter<T, A>
impl<T: Debug, A: Allocator> Debug for IntoIter<T, A>
impl<T, A: Allocator> AsRef<[T]> for IntoIter<T, A>
impl<T: Send, A: Allocator + Send> Send for IntoIter<T, A>
impl<T: Sync, A: Allocator + Sync> Sync for IntoIter<T, A>
impl<T, A: Allocator> Iterator for IntoIter<T, A>
impl<T, A: Allocator> DoubleEndedIterator for IntoIter<T, A>
impl<T, A: Allocator> ExactSizeIterator for IntoIter<T, A>
impl<T, A: Allocator> FusedIterator for IntoIter<T, A>
impl<T, A: Allocator> TrustedLen for IntoIter<T, A>
impl<T, A> Default for IntoIter<T, A> where A: Allocator + Default
impl<T: Clone, A: Allocator + Clone> Clone for IntoIter<T, A>
impl<T, A: Allocator> Drop for IntoIter<T, A>
```

Source: [`into_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/into_iter.rs#L47).
