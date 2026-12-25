# `clippy::as_underscore` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.63.0.

Message: detects `as _` conversion

## What it does

Checks for the usage of `as _` conversion using inferred type.

## Why restrict this?

The conversion might include lossy conversion or a dangerous cast that might go
undetected due to the type being inferred.

The lint is allowed by default as using `_` is less wordy than always specifying the type.

## Example

```rust,no_run
fn foo(n: usize) {}
let n: u16 = 256;
foo(n as _);
```

Use instead:

```rust,no_run
fn foo(n: usize) {}
let n: u16 = 256;
foo(n as usize);
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L89).
