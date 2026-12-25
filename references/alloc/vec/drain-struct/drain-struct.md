# `std::vec::Drain` struct

`std::vec::Drain`, also `alloc::vec::Drain`.

```rust
pub struct Drain<'a, T: 'a, A: Allocator + 'a = Global> { /* private fields */ }
```

Stable since 1.6.0.

A draining iterator for `Vec<T>`.

This `struct` is created by [`Vec::drain`](../vec-struct/removing-elements/drain.md).
See its documentation for more.

## Example

```rust
let mut v = vec![0, 1, 2];
let iter: std::vec::Drain<'_, _> = v.drain(..);
```

## Trait implementations

```rust
impl<T: Debug, A: Allocator> Debug for Drain<'_, T, A>
impl<'a, T, A: Allocator> AsRef<[T]> for Drain<'a, T, A>
impl<T: Sync, A: Sync + Allocator> Sync for Drain<'_, T, A>
impl<T: Send, A: Send + Allocator> Send for Drain<'_, T, A>
impl<T, A: Allocator> Iterator for Drain<'_, T, A>
impl<T, A: Allocator> DoubleEndedIterator for Drain<'_, T, A>
impl<T, A: Allocator> Drop for Drain<'_, T, A>
impl<T, A: Allocator> ExactSizeIterator for Drain<'_, T, A>
impl<T, A: Allocator> TrustedLen for Drain<'_, T, A>
impl<T, A: Allocator> FusedIterator for Drain<'_, T, A>
```

Source: [`drain.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/drain.rs#L21).
