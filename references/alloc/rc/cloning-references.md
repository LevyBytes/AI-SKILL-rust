# `std::rc`: cloning references with `Rc::clone`

## Cloning references

Creating a new reference to the same allocation as an existing reference counted pointer
is done using the `Clone` trait implemented for [`Rc<T>`](rc-struct/rc-struct.md) and [`Weak<T>`](weak-struct/weak-struct.md).

```rust
use std::rc::Rc;

let foo = Rc::new(vec![1.0, 2.0, 3.0]);
// The two syntaxes below are equivalent.
let a = foo.clone();
let b = Rc::clone(&foo);
// a and b both point to the same memory location as foo.
```

The `Rc::clone(&from)` syntax is the most idiomatic because it conveys more explicitly
the meaning of the code. In the example above, this syntax makes it easier to see that
this code is creating a new reference rather than copying the whole content of foo.

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs).
