# `clippy::unnecessary_lazy_evaluations` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.48.0.

Message: using unnecessary lazy evaluation, which can be replaced with simpler eager evaluation

## What it does

As the counterpart to `or_fun_call`, this lint looks for unnecessary
lazily evaluated closures on `Option` and `Result`.

This lint suggests changing the following functions, when eager evaluation results in
simpler code:

 - `unwrap_or_else` to `unwrap_or`
 - `and_then` to `and`
 - `or_else` to `or`
 - `get_or_insert_with` to `get_or_insert`
 - `ok_or_else` to `ok_or`
 - `then` to `then_some` (for msrv >= 1.62.0)

## Why is this bad?

Using eager evaluation is shorter and simpler in some cases.

## Known problems

It is possible, but not recommended for `Deref` and `Index` to have
side effects. Eagerly evaluating them can change the semantics of the program.

## Example

```rust,no_run
let opt: Option<u32> = None;

opt.unwrap_or_else(|| 42);
```

Use instead:

```rust,no_run
let opt: Option<u32> = None;

opt.unwrap_or(42);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4441).
