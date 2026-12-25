# `clippy::needless_ifs` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.72.0.

Message: checks for empty if branches

## What it does

Checks for empty `if` branches with no else branch.

## Why is this bad?

It can be entirely omitted, and often the condition too.

## Known issues

This will usually only suggest to remove the `if` statement, not the condition. Other lints
such as `no_effect` will take care of removing the condition if it's unnecessary.

## Example

```rust,ignore
if really_expensive_condition(&i) {}
if really_expensive_condition_with_side_effects(&mut i) {}
```

Use instead:

```rust,ignore
// <omitted>
really_expensive_condition_with_side_effects(&mut i);
```

## Past names

- `clippy::needless_if`

Source: [`needless_ifs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_ifs.rs#L9).
