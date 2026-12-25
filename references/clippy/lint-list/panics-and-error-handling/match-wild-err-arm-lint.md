# `clippy::match_wild_err_arm` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: a `match` with `Err(_)` arm and take drastic actions

## What it does

Checks for arm which matches all errors with `Err(_)`
and take drastic actions like `panic!`.

## Why is this bad?

It is generally a bad practice, similar to
catching all exceptions in java with `catch(Exception)`

## Example

```rust,no_run
let x: Result<i32, &str> = Ok(3);
match x {
    Ok(_) => println!("ok"),
    Err(_) => panic!("err"),
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L530).
