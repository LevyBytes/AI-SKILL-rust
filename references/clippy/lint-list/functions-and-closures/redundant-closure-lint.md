# `clippy::redundant_closure` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: redundant closures, i.e., `|a| foo(a)` (which can be written as just `foo`)

## What it does

Checks for closures which just call another function where
the function can be called directly. `unsafe` functions, calls where types
get adjusted or where the callee is marked `#[track_caller]` are ignored.

## Why is this bad?

Needlessly creating a closure adds code for no benefit
and gives the optimizer more work.

## Example

```rust,ignore
xs.map(|x| foo(x))
```

Use instead:

```rust,ignore
// where `foo(_)` is a plain function that takes the exact argument type of `x`.
xs.map(foo)
```

Source: [`eta_reduction.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/eta_reduction.rs#L20).
