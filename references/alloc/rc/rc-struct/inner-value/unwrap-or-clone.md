# `Rc`: `unwrap_or_clone`

```rust
pub fn unwrap_or_clone(this: Self) -> T
```

`impl<T: Clone, A: Allocator> Rc<T, A>`. Stable since 1.76.0.

If we have the only reference to `T` then unwrap it. Otherwise, clone `T` and return the
clone.

Assuming `rc_t` is of type `Rc<T>`, this function is functionally equivalent to
`(*rc_t).clone()`, but will avoid cloning the inner value where possible.

## Examples

```rust
# use std::{ptr, rc::Rc};
let inner = String::from("test");
let ptr = inner.as_ptr();

let rc = Rc::new(inner);
let inner = Rc::unwrap_or_clone(rc);
// The inner value was not cloned
assert!(ptr::eq(ptr, inner.as_ptr()));

let rc = Rc::new(inner);
let rc2 = rc.clone();
let inner = Rc::unwrap_or_clone(rc);
// Because there were 2 references, we had to clone the inner value.
assert!(!ptr::eq(ptr, inner.as_ptr()));
// `rc2` is the last reference, so when we unwrap it we get back
// the original `String`.
let inner = Rc::unwrap_or_clone(rc2);
assert!(ptr::eq(ptr, inner.as_ptr()));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2249).
