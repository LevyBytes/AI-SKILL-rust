# `std::rc::Weak` struct

`std::rc::Weak`, also `alloc::rc::Weak`.

```rust
pub struct Weak<T: ?Sized, A: Allocator = Global> { /* private fields */ }
```

Stable since 1.4.0.

`Weak` is a version of [`Rc`](../rc-struct/rc-struct.md) that holds a non-owning reference to the
managed allocation.

The allocation is accessed by calling [`upgrade`](upgrade.md) on the `Weak`
pointer, which returns an [`Option<Rc<T>>`](../../../core/option/option-enum/option-enum.md).

Since a `Weak` reference does not count towards ownership, it will not
prevent the value stored in the allocation from being dropped, and `Weak` itself makes no
guarantees about the value still being present. Thus it may return [`None`](../../../core/option/option-enum/option-enum.md)
when [`upgrade`](upgrade.md)d. Note however that a `Weak` reference *does* prevent the allocation
itself (the backing store) from being deallocated.

A `Weak` pointer is useful for keeping a temporary reference to the allocation
managed by [`Rc`](../rc-struct/rc-struct.md) without preventing its inner value from being dropped. It is also used to
prevent circular references between [`Rc`](../rc-struct/rc-struct.md) pointers, since mutual owning references
would never allow either [`Rc`](../rc-struct/rc-struct.md) to be dropped. For example, a tree could
have strong [`Rc`](../rc-struct/rc-struct.md) pointers from parent nodes to children, and `Weak`
pointers from children back to their parents.

The typical way to obtain a `Weak` pointer is to call [`Rc::downgrade`](../rc-struct/downgrade.md).

## Trait implementations

```rust
impl<T: ?Sized, A: Allocator> !Send for Weak<T, A>
impl<T: ?Sized, A: Allocator> !Sync for Weak<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized, A: Allocator> CoerceUnsized<Weak<U, A>> for Weak<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<Weak<U>> for Weak<T>
impl<T: ?Sized> CloneFromCell for Weak<T>
impl<T: ?Sized, A: Allocator> Drop for Weak<T, A>
impl<T: ?Sized, A: AllocatorClone> Clone for Weak<T, A>
impl<T: ?Sized, A: AllocatorClone> UseCloned for Weak<T, A>
impl<T: ?Sized, A: Allocator> Debug for Weak<T, A>
impl<T> Default for Weak<T>
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3304).
