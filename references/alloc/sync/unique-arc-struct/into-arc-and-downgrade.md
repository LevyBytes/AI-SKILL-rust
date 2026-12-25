# `UniqueArc`: `downgrade` for weak references and `into_arc` for sharing

## `into_arc`

```rust
#[must_use]
pub fn into_arc(this: Self) -> Arc<T, A>
```

`impl<T: ?Sized, A: Allocator> UniqueArc<T, A>`. Nightly-only: `unique_rc_arc`.

Converts the `UniqueArc` into a regular [`Arc`](../arc-struct/arc-struct.md).

This consumes the `UniqueArc` and returns a regular [`Arc`](../arc-struct/arc-struct.md) that contains the `value` that
is passed to `into_arc`.

Any weak references created before this method is called can now be upgraded to strong
references.

## `downgrade`

```rust
#[must_use]
pub fn downgrade(this: &Self) -> Weak<T, A>
```

`impl<T: ?Sized, A: AllocatorClone> UniqueArc<T, A>`. Nightly-only: `unique_rc_arc`.

Creates a new weak reference to the `UniqueArc`.

Attempting to upgrade this weak reference will fail before the `UniqueArc` has been converted
to a [`Arc`](../arc-struct/arc-struct.md) using [`UniqueArc::into_arc`](#into_arc).

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L5006).
