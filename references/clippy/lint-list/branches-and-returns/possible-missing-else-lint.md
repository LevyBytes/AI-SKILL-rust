# `clippy::possible_missing_else` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.91.0.

Message: possibly missing `else`

## What it does

Checks for an `if` expression followed by either a block or another `if` that
looks like it should have an `else` between them.

## Why is this bad?

This is probably some refactoring remnant, even if the code is correct, it
might look confusing.

## Example

```rust,ignore
if foo {
} { // looks like an `else` is missing here
}

if foo {
} if bar { // looks like an `else` is missing here
}
```

Source: [`formatting.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/formatting.rs#L29).
