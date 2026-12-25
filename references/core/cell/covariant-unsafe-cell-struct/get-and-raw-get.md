# `CovariantUnsafeCell`: raw pointers with `get` and `raw_get`

## `get`

```rust
pub const fn get(&self) -> NonNull<T>
```

`impl<T: ?Sized> CovariantUnsafeCell<T>`. Nightly-only: `covariant_unsafe_cell`; const is nightly-only: `covariant_unsafe_cell`.

Gets a mutable non-null pointer to the wrapped value.

This can be cast to a pointer of any kind. When creating (shared or mutable) references, you
must uphold the aliasing rules; see [the `UnsafeCell` type-level docs](../unsafe-cell-struct/aliasing-rules.md#aliasing-rules) for more discussion
and caveats.

### Examples

```rust
#![feature(covariant_unsafe_cell)]
use std::cell::CovariantUnsafeCell;
use std::ptr::NonNull;

let uc = CovariantUnsafeCell::new(5);

let ptr: NonNull<i32> = uc.get();
```

## `raw_get`

```rust
pub const fn raw_get(this: *const Self) -> *mut T
```

`impl<T: ?Sized> CovariantUnsafeCell<T>`. Nightly-only: `covariant_unsafe_cell`; const is nightly-only: `covariant_unsafe_cell`.

Gets a mutable pointer to the wrapped value.
The difference from [`get`](#get) is that this function accepts a raw pointer,
which is useful to avoid the creation of temporary references.

This can be cast to a pointer of any kind. When creating (shared or mutable) references, you
must uphold the aliasing rules; see [the `UnsafeCell` type-level docs] for more discussion
and caveats.

### Examples

Gradual initialization of an `CovariantUnsafeCell` requires `raw_get`, as
calling `get` would require creating a reference to uninitialized data:

```rust
#![feature(covariant_unsafe_cell)]
use std::cell::CovariantUnsafeCell;
use std::mem::MaybeUninit;

let m = MaybeUninit::<CovariantUnsafeCell<i32>>::uninit();
unsafe { CovariantUnsafeCell::raw_get(m.as_ptr()).write(5); }
// avoid below which references to uninitialized data
// unsafe { CovariantUnsafeCell::get(&*m.as_ptr()).write(5); }
let uc = unsafe { m.assume_init() };

assert_eq!(uc.into_inner(), 5);
```

Source: [`covariant_unsafe_cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/covariant_unsafe_cell.rs#L90).
