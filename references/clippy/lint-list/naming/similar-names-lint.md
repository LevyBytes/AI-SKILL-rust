# `clippy::similar_names` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: similarly named items and bindings

## What it does

Checks for names that are very similar and thus confusing. In particular,
the lint checks for names with a single character change.

It does not warn about names that have a single additional character at
the beginning nor the end; only insertions in the middle are considered.

Note: this lint looks for similar names throughout each
scope. To allow it, you need to allow it on the scope
level, not on the name that is reported.

## Why is this bad?

It's hard to distinguish between names that differ only
by a single character.

## Example

```rust,ignore
let checked_exp = something;
let checked_eap = something_else;
```

## Example 2

```rust,ignore
let orange = val;
let ornange = val2;
```

Source: [`non_expressive_names.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_expressive_names.rs#L52).
