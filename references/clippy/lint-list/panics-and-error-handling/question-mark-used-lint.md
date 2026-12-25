# `clippy::question_mark_used` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.69.0.

Message: checks if the `?` operator is used

## What it does

Checks for expressions that use the `?` operator and rejects them.

## Why restrict this?

Sometimes code wants to avoid the `?` operator because for instance a local
block requires a macro to re-throw errors to attach additional information to the
error.

## Example

```rust,ignore
let result = expr?;
```

Could be written:

```rust,ignore
utility_macro!(expr);
```

Source: [`question_mark_used.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/question_mark_used.rs#L6).
