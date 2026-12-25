# `clippy::almost_complete_range` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.68.0.

Message: almost complete range

## What it does

Checks for ranges which almost include the entire range of letters from 'a' to 'z'
or digits from '0' to '9', but don't because they're a half open range.

## Why is this bad?

This (`'a'..'z'`) is almost certainly a typo meant to include all letters.

## Example

```rust,no_run
let _ = 'a'..'z';
```

Use instead:

```rust,no_run
let _ = 'a'..='z';
```

## Past names

- `clippy::almost_complete_letter_range`

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`almost_complete_range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/almost_complete_range.rs#L9).
