# `clippy::try_err` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.38.0.

Message: return errors explicitly rather than hiding them behind a `?`

## What it does

Checks for usage of `Err(x)?`.

## Why restrict this?

The `?` operator is designed to allow calls that
can fail to be easily chained. For example, `foo()?.bar()` or
`foo(bar()?)`. Because `Err(x)?` can't be used that way (it will
always return), it is more clear to write `return Err(x)`.

## Example

```rust,no_run
fn foo(fail: bool) -> Result<i32, String> {
    if fail {
      Err("failed")?;
    }
    Ok(0)
}
```

Could be written:

```rust,no_run
fn foo(fail: bool) -> Result<i32, String> {
    if fail {
      return Err("failed".into());
    }
    Ok(0)
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L907).
