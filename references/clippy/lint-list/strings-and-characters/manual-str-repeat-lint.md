# `clippy::manual_str_repeat` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.54.0.

Message: manual implementation of `str::repeat`

## What it does

Checks for manual implementations of `str::repeat`

## Why is this bad?

These are both harder to read, as well as less performant.

## Example

```rust,no_run
let x: String = std::iter::repeat('x').take(10).collect();
```

Use instead:

```rust,no_run
let x: String = "x".repeat(10);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2134).
