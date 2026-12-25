# `std::fmt::write` function

```rust
pub fn write(output: &mut dyn Write, fmt: Arguments<'_>) -> Result
```

`std::fmt::write`, also `core::fmt::write`. Stable since 1.0.0.

Takes an output stream and an `Arguments` struct that can be precompiled with
the `format_args!` macro.

The arguments will be formatted according to the specified format string
into the output stream provided.

## Examples

Basic usage:

```rust
use std::fmt;

let mut output = String::new();
fmt::write(&mut output, format_args!("Hello {}!", "world"))
    .expect("Writing to a `String` should not fail");
assert_eq!(output, "Hello world!");
```

Please note that using [`write!`](../macros/write-macro.md) might be preferable. Example:

```rust
use std::fmt::Write;

let mut output = String::new();
write!(&mut output, "Hello {}!", "world")
    .expect("Writing to a `String` should not fail");
assert_eq!(output, "Hello world!");
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1631).
