# `clippy::ifs_same_cond` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: consecutive `if`s with the same condition

## What it does

Checks for consecutive `if`s with the same condition.

## Why is this bad?

This is probably a copy & paste error.

## Example

```rust,ignore
if a == b {
    …
} else if a == b {
    …
}
```

Note that this lint ignores all conditions with a function call as it could
have side effects:

```rust,ignore
if foo() {
    …
} else if foo() { // not linted
    …
}
```

## Configuration

- [`ignore-interior-mutability`](../../configuration/lint-configuration/send-await-mutability-and-unsafe-macro-options.md#ignore-interior-mutability) (default: `["bytes::Bytes"]`)

Source: [`ifs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ifs/mod.rs#L87).
