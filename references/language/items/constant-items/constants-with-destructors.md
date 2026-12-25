# Constants with destructors

r[items.const.destructor]

Constants can contain destructors. Destructors are run when the value goes out of scope.

```rust
struct TypeWithDestructor(i32);

impl Drop for TypeWithDestructor {
    fn drop(&mut self) {
        println!("Dropped. Held {}.", self.0);
    }
}

const ZERO_WITH_DESTRUCTOR: TypeWithDestructor = TypeWithDestructor(0);

fn create_and_drop_zero_with_destructor() {
    let x = ZERO_WITH_DESTRUCTOR;
    // x gets dropped at end of function, calling drop.
    // prints "Dropped. Held 0.".
}
```

Source: [`constant-items`](https://doc.rust-lang.org/1.100.1/reference/items/constant-items.html#constants-with-destructors).
