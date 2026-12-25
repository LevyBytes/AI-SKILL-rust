# `Rc`: equality with `PartialEq`

```rust
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for Rc<T, A> {
    fn eq(&self, other: &Rc<T, A>) -> bool;
    fn ne(&self, other: &Rc<T, A>) -> bool;
}
```

Stable since 1.0.0.

## `eq`

Equality for two `Rc`s.

Two `Rc`s are equal if their inner values are equal, even if they are
stored in different allocation.

If `T` also implements `Eq` (implying reflexivity of equality),
two `Rc`s that point to the same allocation are
always equal.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

assert!(five == Rc::new(5));
```

## `ne`

Inequality for two `Rc`s.

Two `Rc`s are not equal if their inner values are not equal.

If `T` also implements `Eq` (implying reflexivity of equality),
two `Rc`s that point to the same allocation are
always equal.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

assert!(five != Rc::new(6));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2751).
