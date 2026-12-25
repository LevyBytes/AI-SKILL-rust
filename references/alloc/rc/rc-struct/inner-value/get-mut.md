# `Rc`: `get_mut`

```rust
pub fn get_mut(this: &mut Self) -> Option<&mut T>
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Stable since 1.4.0.

Returns a mutable reference into the given `Rc`, if there are
no other `Rc` or [`Weak`](../../weak-struct/weak-struct.md) pointers to the same allocation.

Returns [`None`](../../../../core/option/option-enum/option-enum.md) otherwise, because it is not safe to
mutate a shared value.

See also [`make_mut`](make-mut.md), which will [`clone`](../../../../core/clone/clone-trait/clone-and-clone-from.md)
the inner value when there are other `Rc` pointers.

## Examples

```rust
use std::rc::Rc;

let mut x = Rc::new(3);
*Rc::get_mut(&mut x).unwrap() = 4;
assert_eq!(*x, 4);

let _y = Rc::clone(&x);
assert!(Rc::get_mut(&mut x).is_none());
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2021).
