# `clippy::unreadable_literal` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: long literal without underscores

## What it does

Warns if a long integral or floating-point constant does
not contain underscores.

## Why is this bad?

Reading long numbers is difficult without separators.

## Example

```rust,no_run
# let _: u64 =
61864918973511
# ;
```

Use instead:

```rust,no_run
# let _: u64 =
61_864_918_973_511
# ;
```

## Configuration

- [`unreadable-literal-lint-fractions`](../../configuration/lint-configuration/code-style/numeric-literal-and-bit-mask-options.md#unreadable-literal-lint-fractions): Should the fraction of a decimal be linted to include separators. (default: `true`)

Source: [`literal_representation.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/literal_representation.rs#L101).
