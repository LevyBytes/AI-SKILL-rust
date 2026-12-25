# `clippy::obfuscated_if_else` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.64.0.

Message: use of `.then_some(..).unwrap_or(..)` can be written more clearly with `if .. else ..`

## What it does

Checks for unnecessary method chains that can be simplified into `if .. else ..`.

## Why is this bad?

This can be written more clearly with `if .. else ..`

## Limitations

This lint currently only looks for usages of
`.{then, then_some}(..).{unwrap_or, unwrap_or_else, unwrap_or_default}(..)`, but will be expanded
to account for similar patterns.

## Example

```rust,no_run
let x = true;
x.then_some("a").unwrap_or("b");
```

Use instead:

```rust,no_run
let x = true;
if x { "a" } else { "b" };
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2828).
