# `Rc`: what `Drop` does

```rust
impl<T: ?Sized, A: Allocator> Drop for Rc<T, A> {
    fn drop(&mut self);
}
```

Stable since 1.0.0.

Drops the `Rc`.

This will decrement the strong reference count. If the strong reference
count reaches zero then the only other references (if any) are
[`Weak`](../weak-struct/weak-struct.md), so we `drop` the inner value.

## Examples

```rust
use std::rc::Rc;

struct Foo;

impl Drop for Foo {
    fn drop(&mut self) {
        println!("dropped!");
    }
}

let foo  = Rc::new(Foo);
let foo2 = Rc::clone(&foo);

drop(foo);    // Doesn't print anything
drop(foo2);   // Prints "dropped!"
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2569).
