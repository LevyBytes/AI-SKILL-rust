# `UnsafeCell`: raw pointers with `get` and `raw_get`

## `get`

```rust
pub const fn get(&self) -> *mut T
```

`impl<T: ?Sized> UnsafeCell<T>`. Stable since 1.0.0; const since 1.32.0.

Gets a mutable pointer to the wrapped value.

This can be cast to a pointer of any kind. When creating (shared or mutable) references, you
must uphold the aliasing rules; see [the type-level docs](aliasing-rules.md#aliasing-rules) for
more discussion and caveats.

This is equivalent to casting `self` to a raw pointer and then casting that raw
pointer to `*mut T`.

### Examples

```rust
use std::cell::UnsafeCell;

let uc = UnsafeCell::new(5);

let five = uc.get();
```

## `raw_get`

```rust
pub const fn raw_get(this: *const Self) -> *mut T
```

`impl<T: ?Sized> UnsafeCell<T>`. Stable since 1.56.0; const since 1.56.0.

Gets a mutable pointer to the wrapped value.
The difference from [`get`](#get) is that this function accepts a raw pointer,
which is useful to avoid the creation of temporary references.

This can be cast to a pointer of any kind. When creating (shared or mutable) references, you
must uphold the aliasing rules; see [the type-level docs](aliasing-rules.md#aliasing-rules) for
more discussion and caveats.

This is equivalent to casting `this` to `*mut T`.

### Examples

Gradual initialization of an `UnsafeCell` requires `raw_get`, as
calling `get` would require creating a reference to uninitialized data:

```rust
use std::cell::UnsafeCell;
use std::mem::MaybeUninit;

let m = MaybeUninit::<UnsafeCell<i32>>::uninit();
unsafe { UnsafeCell::raw_get(m.as_ptr()).write(5); }
// avoid below which references to uninitialized data
// unsafe { UnsafeCell::get(&*m.as_ptr()).write(5); }
let uc = unsafe { m.assume_init() };

assert_eq!(uc.into_inner(), 5);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2434).
