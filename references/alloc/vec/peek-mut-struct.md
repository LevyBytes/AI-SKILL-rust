# `std::vec::PeekMut` struct

```rust
pub struct PeekMut<'a, T, A: Allocator = Global> { /* private fields */ }
```

`std::vec::PeekMut`, also `alloc::vec::PeekMut`. Nightly-only: `vec_peek_mut`.

Structure wrapping a mutable reference to the last item in a
`Vec`.

This `struct` is created by the [`peek_mut`](vec-struct/peek-mut.md) method on [`Vec`](vec-struct/vec-struct.md). See
its documentation for more.

## `pop`

```rust
pub fn pop(this: Self) -> T
```

`impl<'a, T, A: Allocator> PeekMut<'a, T, A>`. Nightly-only: `vec_peek_mut`.

Removes the peeked value from the vector and returns it.

## Trait implementations

```rust
impl<T: Debug, A: Allocator> Debug for PeekMut<'_, T, A>
impl<'a, T, A: Allocator> Deref for PeekMut<'a, T, A>
impl<'a, T, A: Allocator> DerefMut for PeekMut<'a, T, A>
```

Source: [`peek_mut.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/peek_mut.rs#L15).
