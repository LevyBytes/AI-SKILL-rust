# `Rc`: `try_unwrap`

```rust
pub fn try_unwrap(this: Self) -> Result<T, Self>
```

`impl<T, A: Allocator> Rc<T, A>`. Stable since 1.4.0.

Returns the inner value, if the `Rc` has exactly one strong reference.

Otherwise, an [`Err`](../../../../core/result/result-enum/result-enum.md) is returned with the same `Rc` that was
passed in.

This will succeed even if there are outstanding weak references.

## Examples

```rust
use std::rc::Rc;

let x = Rc::new(3);
assert_eq!(Rc::try_unwrap(x), Ok(3));

let x = Rc::new(4);
let _y = Rc::clone(&x);
assert_eq!(*Rc::try_unwrap(x).unwrap_err(), 4);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L983).
