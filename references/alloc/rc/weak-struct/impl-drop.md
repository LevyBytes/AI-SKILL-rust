# `std::rc::Weak`: what `Drop` does

```rust
impl<T: ?Sized, A: Allocator> Drop for Weak<T, A> {
    fn drop(&mut self);
}
```

Stable since 1.4.0.

Drops the `Weak` pointer.

## Examples

```rust
use std::rc::{Rc, Weak};

struct Foo;

impl Drop for Foo {
    fn drop(&mut self) {
        println!("dropped!");
    }
}

let foo = Rc::new(Foo);
let weak_foo = Rc::downgrade(&foo);
let other_weak_foo = Weak::clone(&weak_foo);

drop(weak_foo);   // Doesn't print anything
drop(foo);        // Prints "dropped!"

assert!(other_weak_foo.upgrade().is_none());
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3766).
