# `clippy::unneeded_struct_pattern` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.86.0.

Message: using struct pattern to match against unit variant

## What it does

Checks for struct patterns that match against unit variant.

## Why is this bad?

Struct pattern `{ }` or `{ .. }` is not needed for unit variant.

## Example

```rust,no_run
match Some(42) {
    Some(v) => v,
    None { .. } => 0,
};
// Or
match Some(42) {
    Some(v) => v,
    None { } => 0,
};
```

Use instead:

```rust,no_run
match Some(42) {
    Some(v) => v,
    None => 0,
};
```

Source: [`unneeded_struct_pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unneeded_struct_pattern.rs#L8).
