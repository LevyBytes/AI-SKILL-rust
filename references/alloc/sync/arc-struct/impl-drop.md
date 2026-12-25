# `Arc`: what `Drop` does

```rust
impl<T: ?Sized, A: Allocator> Drop for Arc<T, A> {
    fn drop(&mut self);
}
```

Stable since 1.0.0.

Drops the `Arc`.

This will decrement the strong reference count. If the strong reference
count reaches zero then the only other references (if any) are
[`Weak`](../weak-struct/weak-struct.md), so we `drop` the inner value.

## Examples

```rust
use std::sync::Arc;

struct Foo;

impl Drop for Foo {
    fn drop(&mut self) {
        println!("dropped!");
    }
}

let foo  = Arc::new(Foo);
let foo2 = Arc::clone(&foo);

drop(foo);    // Doesn't print anything
drop(foo2);   // Prints "dropped!"
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2955).
