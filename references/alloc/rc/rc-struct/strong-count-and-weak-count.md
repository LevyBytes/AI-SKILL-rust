# `Rc`: counting pointers with `strong_count` and `weak_count`

## `weak_count`

```rust
pub fn weak_count(this: &Self) -> usize
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Stable since 1.15.0.

Gets the number of [`Weak`](../weak-struct/weak-struct.md) pointers to this allocation.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);
let _weak_five = Rc::downgrade(&five);

assert_eq!(1, Rc::weak_count(&five));
```

## `strong_count`

```rust
pub fn strong_count(this: &Self) -> usize
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Stable since 1.15.0.

Gets the number of strong (`Rc`) pointers to this allocation.

### Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);
let _also_five = Rc::clone(&five);

assert_eq!(2, Rc::strong_count(&five));
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1879).
