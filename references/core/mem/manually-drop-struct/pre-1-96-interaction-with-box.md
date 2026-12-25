# `ManuallyDrop`: undefined behavior with `Box` before Rust 1.96

## Pre-`1.96` Interaction with `Box`

Before Rust `1.96.0`, if you had a `ManuallyDrop<T>`, where the type `T`
was a `Box` or contained a `Box` inside, then dropping the `T` followed by
moving the `ManuallyDrop<T>` was [considered to be undefined
behavior](https://github.com/rust-lang/unsafe-code-guidelines/issues/245).
That is, the following code caused undefined behavior:

```rust,no_run
use std::mem::ManuallyDrop;

let mut x = ManuallyDrop::new(Box::new(42));
unsafe {
    ManuallyDrop::drop(&mut x);
}
let y = x; // Undefined behavior! (pre 1.96.0)
```

Note that this could also have happen with a generic type where the user of
the library providing it could substitute the generic for a `Box<_>` and
then move the library type:

```rust,no_run
use std::mem::ManuallyDrop;

pub struct BadOption<T> {
    // Invariant: Has been dropped if `is_some` is false.
    value: ManuallyDrop<T>,
    is_some: bool,
}
impl<T> BadOption<T> {
    pub fn new(value: T) -> Self {
        Self { value: ManuallyDrop::new(value), is_some: true }
    }
    pub fn change_to_none(&mut self) {
        if self.is_some {
            self.is_some = false;
            unsafe {
                // SAFETY: `value` hasn't been dropped yet, as per the invariant
                // (This is actually unsound pre rust 1.96.0!)
                ManuallyDrop::drop(&mut self.value);
            }
        }
    }
}

// In another crate:

let mut option = BadOption::new(Box::new(42));
option.change_to_none();
let option2 = option; // Undefined behavior! (pre 1.96)
```

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L156).
