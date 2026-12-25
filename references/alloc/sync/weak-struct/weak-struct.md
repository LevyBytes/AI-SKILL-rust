# `std::sync::Weak` struct

`std::sync::Weak`, also `alloc::sync::Weak`.

```rust
pub struct Weak<T: ?Sized, A: Allocator = Global> { /* private fields */ }
```

Stable since 1.4.0.

`Weak` is a version of [`Arc`](../arc-struct/arc-struct.md) that holds a non-owning reference to the
managed allocation.

The allocation is accessed by calling [`upgrade`](upgrade.md) on the `Weak`
pointer, which returns an [`Option<Arc<T>>`](../../../core/option/option-enum/option-enum.md).

Since a `Weak` reference does not count towards ownership, it will not
prevent the value stored in the allocation from being dropped, and `Weak` itself makes no
guarantees about the value still being present. Thus it may return [`None`](../../../core/option/option-enum/option-enum.md)
when [`upgrade`](upgrade.md)d. Note however that a `Weak` reference *does* prevent the allocation
itself (the backing store) from being deallocated.

A `Weak` pointer is useful for keeping a temporary reference to the allocation
managed by [`Arc`](../arc-struct/arc-struct.md) without preventing its inner value from being dropped. It is also used to
prevent circular references between [`Arc`](../arc-struct/arc-struct.md) pointers, since mutual owning references
would never allow either [`Arc`](../arc-struct/arc-struct.md) to be dropped. For example, a tree could
have strong [`Arc`](../arc-struct/arc-struct.md) pointers from parent nodes to children, and `Weak`
pointers from children back to their parents.

The typical way to obtain a `Weak` pointer is to call [`Arc::downgrade`](../arc-struct/downgrade.md).

## Trait implementations

```rust
impl<T: ?Sized + Sync + Send, A: Allocator + Send + Sync> Send for Weak<T, A>
impl<T: ?Sized + Sync + Send, A: Allocator + Send + Sync> Sync for Weak<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized, A: Allocator> CoerceUnsized<Weak<U, A>> for Weak<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<Weak<U>> for Weak<T>
impl<T: ?Sized> CloneFromCell for Weak<T>
impl<T: ?Sized, A: Allocator> Debug for Weak<T, A>
impl<T: ?Sized, A: AllocatorClone> Clone for Weak<T, A>
impl<T: ?Sized, A: AllocatorClone> UseCloned for Weak<T, A>
impl<T> Default for Weak<T>
impl<T: ?Sized, A: Allocator> Drop for Weak<T, A>
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L360).
