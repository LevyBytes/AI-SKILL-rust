# `clippy::question_mark` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: checks for expressions that could be replaced by the `?` operator

## What it does

Checks for expressions that could be replaced by the `?` operator.

## Why is this bad?

Using the `?` operator is shorter and more idiomatic.

## Example

```rust,ignore
if option.is_none() {
    return None;
}
```

Could be written:

```rust,ignore
option?;
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`question_mark.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/question_mark.rs#L29).
