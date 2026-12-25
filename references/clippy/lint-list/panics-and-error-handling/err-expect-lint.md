# `clippy::err_expect` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.62.0.

Message: using `.err().expect("")` when `.expect_err("")` can be used

## What it does

Checks for `.err().expect()` calls on the `Result` type.

## Why is this bad?

`.expect_err()` can be called directly to avoid the extra type conversion from `err()`.

## Example

```rust,should_panic
let x: Result<u32, &str> = Ok(10);
x.err().expect("Testing err().expect()");
```

Use instead:

```rust,should_panic
let x: Result<u32, &str> = Ok(10);
x.expect_err("Testing expect_err");
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L608).
