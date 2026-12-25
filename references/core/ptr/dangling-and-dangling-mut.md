# `std::ptr`: `dangling` and `dangling_mut`

## `dangling`

```rust
#[must_use]
pub const fn dangling<T>() -> *const T
```

`std::ptr::dangling`, also `core::ptr::dangling`. Stable since 1.84.0; const since 1.84.0.

Creates a new pointer that is dangling, but non-null and well-aligned.

This is useful for initializing types which lazily allocate, like
`Vec::new` does.

Note that the address of the returned pointer may potentially
be that of a valid pointer, which means this must not be used
as a "not yet initialized" sentinel value.
Types that lazily allocate must track initialization by some other means.

## `dangling_mut`

```rust
#[must_use]
pub const fn dangling_mut<T>() -> *mut T
```

`std::ptr::dangling_mut`, also `core::ptr::dangling_mut`. Stable since 1.84.0; const since 1.84.0.

Creates a new pointer that is dangling, but non-null and well-aligned.

This is useful for initializing types which lazily allocate, like
`Vec::new` does.

Note that the address of the returned pointer may potentially
be that of a valid pointer, which means this must not be used
as a "not yet initialized" sentinel value.
Types that lazily allocate must track initialization by some other means.

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L941).
