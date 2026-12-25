# `Rc`: `ptr_eq`

```rust
pub fn ptr_eq(this: &Self, other: &Self) -> bool
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Stable since 1.17.0.

Returns `true` if the two `Rc`s point to the same allocation in a vein similar to
[`ptr::eq`](../../../core/ptr/eq-and-addr-eq.md). This function ignores the metadata of  `dyn Trait` pointers.

## Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);
let same_five = Rc::clone(&five);
let other_five = Rc::new(5);

assert!(Rc::ptr_eq(&five, &same_five));
assert!(!Rc::ptr_eq(&five, &other_five));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2112).
