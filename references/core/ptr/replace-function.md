# `std::ptr::replace` function

```rust
pub const unsafe fn replace<T>(dst: *mut T, src: T) -> T
```

`std::ptr::replace`, also `core::ptr::replace`. Stable since 1.0.0; const since 1.83.0.

Moves `src` into the pointed `dst`, returning the previous `dst` value.

Neither value is dropped.

This function is semantically equivalent to [`mem::replace`](../mem/replace-function.md) except that it
operates on raw pointers instead of references. When references are
available, [`mem::replace`](../mem/replace-function.md) should be preferred.

## Safety

Behavior is undefined if any of the following conditions are violated:

* `dst` must be [valid](ptr-module-validity-and-alignment.md#safety) for both reads and writes or `T` must be a ZST.

* `dst` must be properly aligned.

* `dst` must point to a properly initialized value of type `T`.

Note that even if `T` has size `0`, the pointer must be properly aligned.

## Examples

```rust
use std::ptr;

let mut rust = vec!['b', 'u', 's', 't'];

// `mem::replace` would have the same effect without requiring the unsafe
// block.
let b = unsafe {
    ptr::replace(&mut rust[0], 'r')
};

assert_eq!(b, 'b');
assert_eq!(rust, &['r', 'u', 's', 't']);
```

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs#L1582).
