# `clippy::inherent_to_string` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.38.0.

Message: type implements inherent method `to_string()`, but should instead implement the `Display` trait

## What it does

Checks for the definition of inherent methods with a signature of `to_string(&self) -> String`.

## Why is this bad?

This method is also implicitly defined if a type implements the `Display` trait. As the functionality of `Display` is much more versatile, it should be preferred.

## Example

```rust,no_run
pub struct A;

impl A {
    pub fn to_string(&self) -> String {
        "I am A".to_string()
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

Source: [`inherent_to_string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/inherent_to_string.rs#L11).
