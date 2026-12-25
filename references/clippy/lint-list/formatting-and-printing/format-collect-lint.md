# `clippy::format_collect` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.73.0.

Message: `format!`ing every element in a collection, then collecting the strings into a new `String`

## What it does

Checks for usage of `.map(|_| format!(..)).collect::<String>()`.

## Why is this bad?

This allocates a new string for every element in the iterator.
This can be done more efficiently by creating the `String` once and appending to it in `Iterator::fold`,
using either the `write!` macro which supports exactly the same syntax as the `format!` macro,
or concatenating with `+` in case the iterator yields `&str`/`String`.

Note also that `write!`-ing into a `String` can never fail, despite the return type of `write!` being `std::fmt::Result`,
so it can be safely ignored or unwrapped.

## Example

```rust,no_run
fn hex_encode(bytes: &[u8]) -> String {
    bytes.iter().map(|b| format!("{b:02X}")).collect()
}
```

Use instead:

```rust,no_run
use std::fmt::Write;
fn hex_encode(bytes: &[u8]) -> String {
    bytes.iter().fold(String::new(), |mut output, b| {
        let _ = write!(output, "{b:02X}");
        output
    })
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L928).
