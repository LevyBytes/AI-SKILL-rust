# `clippy::serde_api_misuse` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: various things that will negatively affect your serde experience

## What it does

Checks for misuses of the serde API.

## Why is this bad?

Serde is very finicky about how its API should be
used, but the type system can't be used to enforce it (yet?).

## Example

Implementing `Visitor::visit_string` but not
`Visitor::visit_str`.

Source: [`serde_api.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/serde_api.rs#L6).
