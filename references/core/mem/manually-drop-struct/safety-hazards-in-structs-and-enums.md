# `ManuallyDrop`: hazards when it is a field of a struct or enum

## Safety hazards when storing `ManuallyDrop` in a struct or an enum.

Special care is needed when all of the conditions below are met:

* A struct or enum contains a `ManuallyDrop`.
* The `ManuallyDrop` is not inside a `union`.
* The struct or enum is part of public API, or is stored in a struct or an
  enum that is part of public API.
* There is a _safe_ function that drops the contents of the `ManuallyDrop`
  field, and it can be called outside the struct or enum's `Drop` implementation.

In particular, deriving `Debug`, `Clone`, `PartialEq`, `PartialOrd`, `Ord`,
or `Hash` on the struct or enum could be unsound, since the derived
implementations of these traits would access the `ManuallyDrop` field.

For example, in the following code, `derive(Debug)` is unsound in combination
with the `ManuallyDrop::drop` call in `Foo::new`:

```rust,no_run
# use std::mem::ManuallyDrop;
#[derive(Debug)]
pub struct Foo {
    /// Invariant: this value may have been dropped!
    value: ManuallyDrop<String>,
}
impl Foo {
    pub fn new() -> Self {
        let mut temp = Self {
            value: ManuallyDrop::new(String::from("Unsafe rust is hard."))
        };
        unsafe {
            // SAFETY: `value` hasn't been dropped yet.
            ManuallyDrop::drop(&mut temp.value);
        }
        temp
    }
}
```

As one could use the `Debug` implementation to access an already dropped
field:

```rust,ignore
let foo = Foo::new();
println!("{foo:?}"); // Undefined behavior!
```

Note that similar unsoundness can arise without `derive`. The cause of the
unsoundness are public APIs which allow to access an already dropped value
inside `ManuallyDrop`.

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L156).
