# `Arc`: `unwrap_or_clone`

```rust
pub fn unwrap_or_clone(this: Self) -> T
```

`impl<T: Clone, A: Allocator> Arc<T, A>`. Stable since 1.76.0.

If we have the only reference to `T` then unwrap it. Otherwise, clone `T` and return the
clone.

Assuming `arc_t` is of type `Arc<T>`, this function is functionally equivalent to
`(*arc_t).clone()`, but will avoid cloning the inner value where possible.

## Examples

```rust
# use std::{ptr, sync::Arc};
let inner = String::from("test");
let ptr = inner.as_ptr();

let arc = Arc::new(inner);
let inner = Arc::unwrap_or_clone(arc);
// The inner value was not cloned
assert!(ptr::eq(ptr, inner.as_ptr()));

let arc = Arc::new(inner);
let arc2 = arc.clone();
let inner = Arc::unwrap_or_clone(arc);
// Because there were 2 references, we had to clone the inner value.
assert!(!ptr::eq(ptr, inner.as_ptr()));
// `arc2` is the last reference, so when we unwrap it we get back
// the original `String`.
let inner = Arc::unwrap_or_clone(arc2);
assert!(ptr::eq(ptr, inner.as_ptr()));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2758).
