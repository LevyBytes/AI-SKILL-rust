# `clippy::unsafe_derive_deserialize` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.45.0.

Message: deriving `serde::Deserialize` on a type that has methods using `unsafe`

## What it does

Checks for deriving `serde::Deserialize` on a type that
has methods using `unsafe`.

## Why is this bad?

Deriving `serde::Deserialize` will create a constructor
that may violate invariants held by another constructor.

## Example

```rust,ignore
use serde::Deserialize;

#[derive(Deserialize)]
pub struct Foo {
    // ..
}

impl Foo {
    pub fn new() -> Self {
        // setup here ..
    }

    pub unsafe fn parts() -> (&str, &str) {
        // assumes invariants hold
    }
}
```

Source: [`derive/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/derive/mod.rs#L152).
