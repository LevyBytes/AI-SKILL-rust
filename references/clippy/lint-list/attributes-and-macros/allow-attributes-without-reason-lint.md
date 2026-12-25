# `clippy::allow_attributes_without_reason` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.61.0.

Message: ensures that all `allow` and `expect` attributes have a reason

## What it does

Checks for attributes that allow lints without a reason.

## Why restrict this?

Justifying each `allow` helps readers understand the reasoning,
and may allow removing `allow` attributes if their purpose is obsolete.

## Example

```rust,no_run
#![allow(clippy::some_lint)]
```

Use instead:

```rust,no_run
#![allow(clippy::some_lint, reason = "False positive rust-lang/rust-clippy#1002020")]
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L61).
