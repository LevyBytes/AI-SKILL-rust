# `UnsafePinned`: `get`, `raw_get` and `raw_get_mut`

## `get`

```rust
#[must_use]
pub const fn get(&self) -> *mut T
```

`impl<T: ?Sized> UnsafePinned<T>`. Nightly-only: `unsafe_pinned`.

Get mutable access to the contents of a shared `UnsafePinned`.

This can be cast to a pointer of any kind. When creating references, you must uphold the
aliasing rules; see [`UnsafeCell`](../../cell/unsafe-cell-struct/aliasing-rules.md#aliasing-rules) for more discussion and caveats.

```rust,no_run
#![feature(unsafe_pinned)]
use std::pin::UnsafePinned;

unsafe {
    let mut x = UnsafePinned::new(0);
    let ptr = x.get();
    x.get_mut_unchecked().write(1);
    assert_eq!(ptr.read(), 1);
}
```

## `raw_get`

```rust
#[must_use]
pub const fn raw_get(this: *const Self) -> *mut T
```

`impl<T: ?Sized> UnsafePinned<T>`. Nightly-only: `unsafe_pinned`.

Gets an immutable pointer to the wrapped value.

The difference from [`get`](#get) is that this function accepts a raw pointer, which is useful to
avoid the creation of temporary references.

## `raw_get_mut`

```rust
#[must_use]
pub const fn raw_get_mut(this: *mut Self) -> *mut T
```

`impl<T: ?Sized> UnsafePinned<T>`. Nightly-only: `unsafe_pinned`.

Gets a mutable pointer to the wrapped value.

The difference from [`get_mut_pinned`](get-mut-pinned-and-get-mut-unchecked.md#get_mut_pinned) and [`get_mut_unchecked`](get-mut-pinned-and-get-mut-unchecked.md#get_mut_unchecked) is that this function
accepts a raw pointer, which is useful to avoid the creation of temporary references.

Source: [`unsafe_pinned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin/unsafe_pinned.rs#L110).
