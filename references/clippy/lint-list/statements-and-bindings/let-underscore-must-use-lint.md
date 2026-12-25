# `clippy::let_underscore_must_use` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.42.0.

Message: non-binding `let` on a `#[must_use]` expression

## What it does

Checks for `let _ = <expr>` where expr is `#[must_use]`

## Why restrict this?

To ensure that all `#[must_use]` types are used rather than ignored.

## Example

```rust,no_run
fn f() -> Result<u32, u32> {
    Ok(0)
}

let _ = f();
// is_ok() is marked #[must_use]
let _ = f().is_ok();
```

Source: [`let_underscore.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/let_underscore.rs#L68).
