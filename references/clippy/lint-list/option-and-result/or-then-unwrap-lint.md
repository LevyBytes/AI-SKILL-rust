# `clippy::or_then_unwrap` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.61.0.

Message: checks for `.or(…).unwrap()` calls to Options and Results.

## What it does

Checks for `.or(…).unwrap()` calls to Options and Results.

## Why is this bad?

You should use `.unwrap_or(…)` instead for clarity.

## Example

```rust,no_run
# let fallback = "fallback";
// Result
# type Error = &'static str;
# let result: Result<&str, Error> = Err("error");
let value = result.or::<Error>(Ok(fallback)).unwrap();

// Option
# let option: Option<&str> = None;
let value = option.or(Some(fallback)).unwrap();
```

Use instead:

```rust,no_run
# let fallback = "fallback";
// Result
# let result: Result<&str, &str> = Err("error");
let value = result.unwrap_or(fallback);

// Option
# let option: Option<&str> = None;
let value = option.unwrap_or(fallback);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3044).
