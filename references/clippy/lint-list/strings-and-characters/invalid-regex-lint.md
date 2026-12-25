# `clippy::invalid_regex` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: invalid regular expressions

## What it does

Checks [regex](https://crates.io/crates/regex) creation
(with `Regex::new`, `RegexBuilder::new`, or `RegexSet::new`) for correct
regex syntax.

## Why is this bad?

This will lead to a runtime panic.

## Example

```rust,ignore
Regex::new("(")
```

Use instead:

```rust,ignore
Regex::new("\(")
```

Source: [`regex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/regex.rs#L16).
