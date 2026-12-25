# `UniqueRc`: `downgrade` for weak references and `into_rc` for sharing

## `into_rc`

```rust
pub fn into_rc(this: Self) -> Rc<T, A>
```

`impl<T: ?Sized, A: Allocator> UniqueRc<T, A>`. Nightly-only: `unique_rc_arc`.

Converts the `UniqueRc` into a regular [`Rc`](../rc-struct/rc-struct.md).

This consumes the `UniqueRc` and returns a regular [`Rc`](../rc-struct/rc-struct.md) that contains the `value` that
is passed to `into_rc`.

Any weak references created before this method is called can now be upgraded to strong
references.

## `downgrade`

```rust
pub fn downgrade(this: &Self) -> Weak<T, A>
```

`impl<T: ?Sized, A: AllocatorClone> UniqueRc<T, A>`. Nightly-only: `unique_rc_arc`.

Creates a new weak reference to the `UniqueRc`.

Attempting to upgrade this weak reference will fail before the `UniqueRc` has been converted
to a [`Rc`](../rc-struct/rc-struct.md) using [`UniqueRc::into_rc`](#into_rc).

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4526).
