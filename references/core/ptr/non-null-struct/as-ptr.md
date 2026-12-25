# `NonNull`: `as_ptr`

```rust
#[must_use]
pub const fn as_ptr(self) -> *mut T
```

`impl<T: PointeeSized> NonNull<T>`. Stable since 1.25.0; const since 1.32.0.

Acquires the underlying `*mut` pointer.

## Examples

```rust
use std::ptr::NonNull;

let mut x = 0u32;
let ptr = NonNull::new(&mut x).expect("pointer should not be null");

let x_value = unsafe { *ptr.as_ptr() };
assert_eq!(x_value, 0);

unsafe { *ptr.as_ptr() += 2; }
let x_value = unsafe { *ptr.as_ptr() };
assert_eq!(x_value, 2);
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L411).
