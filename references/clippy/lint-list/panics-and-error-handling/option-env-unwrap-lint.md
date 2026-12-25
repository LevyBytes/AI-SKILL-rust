# `clippy::option_env_unwrap` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.43.0.

Message: using `option_env!(...).unwrap()` to get environment variable

## What it does

Checks for usage of `option_env!(...).unwrap()` and
suggests usage of the `env!` macro.

## Why is this bad?

Unwrapping the result of `option_env!` will panic
at run-time if the environment variable doesn't exist, whereas `env!`
catches it at compile-time.

## Example

```rust,no_run
let _ = option_env!("HOME").unwrap();
```

Is better expressed as:

```rust,no_run
let _ = env!("HOME");
```

Source: [`option_env_unwrap.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/option_env_unwrap.rs#L7).
