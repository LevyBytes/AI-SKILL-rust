# `Rc`: total ordering with `Ord`

```rust
impl<T: ?Sized + Ord, A: Allocator> Ord for Rc<T, A> {
    fn cmp(&self, other: &Rc<T, A>) -> Ordering;
}
```

Stable since 1.0.0.

Comparison for two `Rc`s.

The two are compared by calling `cmp()` on their inner values.

## Examples

```rust
use std::rc::Rc;
use std::cmp::Ordering;

let five = Rc::new(5);

assert_eq!(Ordering::Less, five.cmp(&Rc::new(6)));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2896).
