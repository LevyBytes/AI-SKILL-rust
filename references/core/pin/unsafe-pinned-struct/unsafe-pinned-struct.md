# `std::pin::UnsafePinned` struct and why it is not `Unpin`

## `std::pin::UnsafePinned` struct

```rust
#[repr(transparent)]
pub struct UnsafePinned<T: ?Sized> { /* private fields */ }
```

`std::pin::UnsafePinned`, also `core::pin::UnsafePinned`.

Nightly-only: `unsafe_pinned`.

This type provides a way to entirely opt-out of typical aliasing rules;
specifically, `&mut UnsafePinned<T>` is not guaranteed to be a unique pointer.
This also subsumes the effects of `UnsafeCell`, i.e., `&UnsafePinned<T>` may point to data
that is being mutated.

However, even if you define your type like `pub struct Wrapper(UnsafePinned<...>)`, it is still
very risky to have an `&mut Wrapper` that aliases anything else. Many functions that work
generically on `&mut T` assume that the memory that stores `T` is uniquely owned (such as
`mem::swap`). In other words, while having aliasing with `&mut Wrapper` is not immediate
Undefined Behavior, it is still unsound to expose such a mutable reference to code you do not
control! Techniques such as pinning via [`Pin`](../pin-struct/pin-struct.md) are needed to ensure soundness.

Similar to [`UnsafeCell`](../../cell/unsafe-cell-struct/unsafe-cell-struct.md), `UnsafePinned` will not usually show up in
the public API of a library. It is an internal implementation detail of libraries that need to
support aliasing mutable references.

This type blocks niches the same way `UnsafeCell` does.

### Trait implementations

```rust
impl<T: PointeeSized> !UnsafeUnpin for UnsafePinned<T>
impl<T: ?Sized + Sync> Sync for UnsafePinned<T>
impl<T: ?Sized> !Unpin for UnsafePinned<T>
impl<T: Default> Default for UnsafePinned<T>
impl<T> From<T> for UnsafePinned<T>
impl<T: ?Sized> Debug for UnsafePinned<T>
impl<T: CoerceUnsized<U>, U> CoerceUnsized<UnsafePinned<U>> for UnsafePinned<T>
impl<T: DispatchFromDyn<U>, U> DispatchFromDyn<UnsafePinned<U>> for UnsafePinned<T>
```

## `Unpin` for `UnsafePinned<T>`

```rust
impl<T: ?Sized> !Unpin for UnsafePinned<T>
```

Nightly-only: `unsafe_pinned`.

When this type is used, that almost certainly means safe APIs need to use pinning to avoid the
aliases from becoming invalidated. Therefore let's mark this as `!Unpin`. You can always opt
back in to `Unpin` with an `impl` block, provided your API is still sound while unpinned.

Source: [`unsafe_pinned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin/unsafe_pinned.rs#L27).
