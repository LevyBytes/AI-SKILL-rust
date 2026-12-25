# `clippy::unwrap_in_result` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.48.0.

Message: functions of type `Result<..>` or `Option`\<...> that contain `expect()` or `unwrap()`

## What it does

Checks for functions of type `Result` that contain `expect()` or `unwrap()`

## Why restrict this?

These functions promote recoverable errors to non-recoverable errors,
which may be undesirable in code bases which wish to avoid panics,
or be a bug in the specific function.

## Known problems

This can cause false positives in functions that handle both recoverable and non recoverable errors.

## Example

Before:

```rust,no_run
fn divisible_by_3(i_str: String) -> Result<(), String> {
    let i = i_str
        .parse::<i32>()
        .expect("cannot divide the input by three");

    if i % 3 != 0 {
        Err("Number is not divisible by 3")?
    }

    Ok(())
}
```

After:

```rust,no_run
fn divisible_by_3(i_str: String) -> Result<(), String> {
    let i = i_str
        .parse::<i32>()
        .map_err(|e| format!("cannot divide the input by three: {}", e))?;

    if i % 3 != 0 {
        Err("Number is not divisible by 3")?
    }

    Ok(())
}
```

Source: [`unwrap_in_result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unwrap_in_result.rs#L10).
