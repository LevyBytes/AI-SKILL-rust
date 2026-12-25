# `NonNull`: `dangling`

```rust
#[must_use]
pub const fn dangling() -> Self
```

`impl<T: Sized> NonNull<T>`. Stable since 1.25.0; const since 1.36.0.

Creates a new `NonNull` that is dangling, but well-aligned.

This is useful for initializing types which lazily allocate, like
`Vec::new` does.

[Not usable as a marker for "not yet initialized"](../dangling-and-dangling-mut.md#dangling).

## Examples

```rust
use std::ptr::NonNull;

let ptr = NonNull::<u32>::dangling();
// Important: don't try to access the value of `ptr` without
// initializing it first! The pointer is not null but isn't valid either!
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L131).
