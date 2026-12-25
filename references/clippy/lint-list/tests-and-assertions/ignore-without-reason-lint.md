# `clippy::ignore_without_reason` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.88.0.

Message: ignored tests without messages

## What it does

Checks for ignored tests without messages.

## Why is this bad?

The reason for ignoring the test may not be obvious.

## Example

```rust,no_run
#[test]
#[ignore]
fn test() {}
```

Use instead:

```rust,no_run
#[test]
#[ignore = "Some good reason"]
fn test() {}
```

## Note

Clippy can only lint compiled code. For this lint to trigger, you must configure `cargo clippy`
to include test compilation, for instance, by using flags such as `--tests` or `--all-targets`.

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L211).
