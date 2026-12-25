# `clippy::redundant_closure_call` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: throwaway closures called in the expression they are defined

## What it does

Detects closures called in the same expression where they
are defined.

## Why is this bad?

It is unnecessarily adding to the expression's
complexity.

## Example

```rust,no_run
let a = (|| 42)();
```

Use instead:

```rust,no_run
let a = 42;
```

Source: [`redundant_closure_call.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_closure_call.rs#L17).
