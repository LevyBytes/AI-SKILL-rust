# `clippy::manual_rem_euclid` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.64.0.

Message: manually reimplementing `rem_euclid`

## What it does

Checks for an expression like `((x % 4) + 4) % 4` which is a common manual reimplementation
of `x.rem_euclid(4)`.

## Why is this bad?

It's simpler and more readable.

## Example

```rust,no_run
let x: i32 = 24;
let rem = ((x % 4) + 4) % 4;
```

Use instead:

```rust,no_run
let x: i32 = 24;
let rem = x.rem_euclid(4);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`manual_rem_euclid.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_rem_euclid.rs#L13).
