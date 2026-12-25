# `clippy::macro_use_imports` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.44.0.

Message: #\[macro_use\] is no longer needed

## What it does

Checks for `#[macro_use] use...`.

## Why is this bad?

Since the Rust 2018 edition you can import
macro's directly, this is considered idiomatic.

## Example

```rust,ignore
#[macro_use]
extern crate some_crate;

fn main() {
    some_macro!();
}
```

Use instead:

```rust,ignore
use some_crate::some_macro;

fn main() {
    some_macro!();
}
```

Source: [`macro_use.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/macro_use.rs#L13).
