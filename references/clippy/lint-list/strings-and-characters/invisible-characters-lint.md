# `clippy::invisible_characters` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.49.0.

Message: using an invisible character in a string literal, which is confusing

## What it does

Checks for invisible Unicode characters in the code.

## Why is this bad?

Having an invisible character in the code makes for all
sorts of April fools, but otherwise is very much frowned upon.

## Example

You don't see it, but there may be a zero-width space or soft hyphen
some­where in this text.

## Past names

- `clippy::zero_width_space`

Source: [`unicode.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unicode.rs#L12).
