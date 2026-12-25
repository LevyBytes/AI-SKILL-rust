# `clippy::unnecessary_wraps` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.50.0.

Message: functions that only return `Ok` or `Some`

## What it does

Checks for private functions that only return `Ok` or `Some`.

## Why is this bad?

It is not meaningful to wrap values when no `None` or `Err` is returned.

## Known problems

There can be false positives if the function signature is designed to
fit some external requirement.

## Example

```rust,no_run
fn get_cool_number(a: bool, b: bool) -> Option<i32> {
    if a && b {
        return Some(50);
    }
    if a {
        Some(0)
    } else {
        Some(10)
    }
}
```

Use instead:

```rust,no_run
fn get_cool_number(a: bool, b: bool) -> i32 {
    if a && b {
        return 50;
    }
    if a {
        0
    } else {
        10
    }
}
```

## Configuration

- [`avoid-breaking-exported-api`](../../configuration/lint-configuration/public-api-and-item-scope-options.md#avoid-breaking-exported-api) (default: `true`)

Source: [`unnecessary_wraps.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unnecessary_wraps.rs#L19).
