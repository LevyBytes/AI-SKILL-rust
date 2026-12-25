# `UniqueRc`: creating one with `new`, `try_new`, `new_in` and `try_new_in`

## `new`

```rust
pub fn new(value: T) -> Self
```

`impl<T> UniqueRc<T>`. Nightly-only: `unique_rc_arc`.

Creates a new `UniqueRc`.

Weak references to this `UniqueRc` can be created with [`UniqueRc::downgrade`](into-rc-and-downgrade.md#downgrade). Upgrading
these weak references will fail before the `UniqueRc` has been converted into an [`Rc`](../rc-struct/rc-struct.md).
After converting the `UniqueRc` into an [`Rc`](../rc-struct/rc-struct.md), any weak references created beforehand will
point to the new [`Rc`](../rc-struct/rc-struct.md).

## `try_new`

```rust
pub fn try_new(value: T) -> Result<Self, AllocError>
```

`impl<T> UniqueRc<T>`. Nightly-only: `unique_rc_arc`.

Like [`new`](#new), but returns an error if the allocation
fails, instead of calling [`handle_alloc_error`](../../allocation/handle-alloc-error-function.md).

## `new_in`

```rust
#[must_use]
pub fn new_in(value: T, alloc: A) -> Self
```

`impl<T, A: Allocator> UniqueRc<T, A>`. Nightly-only: `unique_rc_arc`.

Creates a new `UniqueRc` in the provided allocator.

Weak references to this `UniqueRc` can be created with [`UniqueRc::downgrade`](into-rc-and-downgrade.md#downgrade). Upgrading
these weak references will fail before the `UniqueRc` has been converted into an [`Rc`](../rc-struct/rc-struct.md).
After converting the `UniqueRc` into an [`Rc`](../rc-struct/rc-struct.md), any weak references created beforehand will
point to the new [`Rc`](../rc-struct/rc-struct.md).

## `try_new_in`

```rust
pub fn try_new_in(value: T, alloc: A) -> Result<Self, AllocError>
```

`impl<T, A: Allocator> UniqueRc<T, A>`. Nightly-only: `unique_rc_arc`.

Like [`new_in`](#new_in), but returns an error if the allocation
fails, instead of calling [`handle_alloc_error`](../../allocation/handle-alloc-error-function.md).

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4318).
