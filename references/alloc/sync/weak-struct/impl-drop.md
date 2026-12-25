# `std::sync::Weak`: what `Drop` does

```rust
impl<T: ?Sized, A: Allocator> Drop for Weak<T, A> {
    fn drop(&mut self);
}
```

Stable since 1.4.0.

Drops the `Weak` pointer.

## Examples

```rust
use std::sync::{Arc, Weak};

struct Foo;

impl Drop for Foo {
    fn drop(&mut self) {
        println!("dropped!");
    }
}

let foo = Arc::new(Foo);
let weak_foo = Arc::downgrade(&foo);
let other_weak_foo = Weak::clone(&weak_foo);

drop(weak_foo);   // Doesn't print anything
drop(foo);        // Prints "dropped!"

assert!(other_weak_foo.upgrade().is_none());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3631).
