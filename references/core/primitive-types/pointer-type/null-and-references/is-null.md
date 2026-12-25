# `pointer`: `is_null` on `*const T` and `*mut T`

## `is_null` for `*const T`

```rust
pub const fn is_null(self) -> bool
```

`impl<T: PointeeSized> *const T`. Stable since 1.0.0; const since 1.84.0.

Returns `true` if the pointer is null.

Note that unsized types have many possible null pointers, as only the
raw data pointer is considered, not their length, vtable, etc.
Therefore, two pointers that are null may still not compare equal to
each other.

### Panics during const evaluation

If this method is used during const evaluation, and `self` is a pointer
that is offset beyond the bounds of the memory it initially pointed to,
then there might not be enough information to determine whether the
pointer is null. This is because the absolute address in memory is not
known at compile time. If the nullness of the pointer cannot be
determined, this method will panic.

In-bounds pointers are never null, so the method will never panic for
such pointers.

### Examples

```rust
let s: &str = "Follow the rabbit";
let ptr: *const u8 = s.as_ptr();
assert!(!ptr.is_null());
```

## `is_null` for `*mut T`

```rust
pub const fn is_null(self) -> bool
```

`impl<T: PointeeSized> *mut T`. Stable since 1.0.0; const since 1.84.0.

Returns `true` if the pointer is null.

Note that unsized types have many possible null pointers, as only the
raw data pointer is considered, not their length, vtable, etc.
Therefore, two pointers that are null may still not compare equal to
each other.

### Panics during const evaluation

If this method is used during const evaluation, and `self` is a pointer
that is offset beyond the bounds of the memory it initially pointed to,
then there might not be enough information to determine whether the
pointer is null. This is because the absolute address in memory is not
known at compile time. If the nullness of the pointer cannot be
determined, this method will panic.

In-bounds pointers are never null, so the method will never panic for
such pointers.

### Examples

```rust
let mut s = [1, 2, 3];
let ptr: *mut u32 = s.as_mut_ptr();
assert!(!ptr.is_null());
```

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/const_ptr.rs#L22), [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mut_ptr.rs).
