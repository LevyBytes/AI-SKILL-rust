# `clippy::redundant_closure_for_method_calls` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.35.0.

Message: redundant closures for method calls

## What it does

Checks for closures which only invoke a method on the closure
argument and can be replaced by referencing the method directly.

## Why is this bad?

It's unnecessary to create the closure.

## Example

```rust,ignore
Some('a').map(|s| s.to_uppercase());
```

may be rewritten as

```rust,ignore
Some('a').map(char::to_uppercase);
```

Source: [`eta_reduction.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/eta_reduction.rs#L46).
