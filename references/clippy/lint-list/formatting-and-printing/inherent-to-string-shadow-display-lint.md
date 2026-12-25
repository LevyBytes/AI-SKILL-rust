# `clippy::inherent_to_string_shadow_display` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.38.0.

Message: type implements inherent method `to_string()`, which gets shadowed by the implementation of the `Display` trait

## What it does

Checks for the definition of inherent methods with a signature of `to_string(&self) -> String` and if the type implementing this method also implements the `Display` trait.

## Why is this bad?

This method is also implicitly defined if a type implements the `Display` trait. The less versatile inherent method will then shadow the implementation introduced by `Display`.

## Example

```rust,no_run
use std::fmt;

pub struct A;

impl A {
    pub fn to_string(&self) -> String {
        "I am A".to_string()
    }
}

impl fmt::Display for A {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "I am A, too")
    }
}
```

Use instead:

```rust,no_run
use std::fmt;

pub struct A;

impl fmt::Display for A {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "I am A")
    }
}
```

Source: [`inherent_to_string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/inherent_to_string.rs#L47).
