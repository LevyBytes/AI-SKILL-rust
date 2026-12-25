# `UniqueArc`: creating one with `new`, `try_new`, `new_in` and `try_new_in`

## `new`

```rust
#[must_use]
pub fn new(value: T) -> Self
```

`impl<T> UniqueArc<T, Global>`. Nightly-only: `unique_rc_arc`.

Creates a new `UniqueArc`.

Weak references to this `UniqueArc` can be created with [`UniqueArc::downgrade`](into-arc-and-downgrade.md#downgrade). Upgrading
these weak references will fail before the `UniqueArc` has been converted into an [`Arc`](../arc-struct/arc-struct.md).
After converting the `UniqueArc` into an [`Arc`](../arc-struct/arc-struct.md), any weak references created beforehand will
point to the new [`Arc`](../arc-struct/arc-struct.md).

## `try_new`

```rust
pub fn try_new(value: T) -> Result<Self, AllocError>
```

`impl<T> UniqueArc<T, Global>`. Nightly-only: `unique_rc_arc`.

Like [`new`](#new), but returns an error if the allocation
fails, instead of calling [`handle_alloc_error`](../../allocation/handle-alloc-error-function.md).

## `new_in`

```rust
#[must_use]
pub fn new_in(data: T, alloc: A) -> Self
```

`impl<T, A: Allocator> UniqueArc<T, A>`. Nightly-only: `unique_rc_arc`.

Creates a new `UniqueArc` in the provided allocator.

Weak references to this `UniqueArc` can be created with [`UniqueArc::downgrade`](into-arc-and-downgrade.md#downgrade). Upgrading
these weak references will fail before the `UniqueArc` has been converted into an [`Arc`](../arc-struct/arc-struct.md).
After converting the `UniqueArc` into an [`Arc`](../arc-struct/arc-struct.md), any weak references created beforehand will
point to the new [`Arc`](../arc-struct/arc-struct.md).

## `try_new_in`

```rust
pub fn try_new_in(data: T, alloc: A) -> Result<Self, AllocError>
```

`impl<T, A: Allocator> UniqueArc<T, A>`. Nightly-only: `unique_rc_arc`.

Like [`new_in`](#new_in), but returns an error if the allocation
fails, instead of calling [`handle_alloc_error`](../../allocation/handle-alloc-error-function.md).

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4797).
