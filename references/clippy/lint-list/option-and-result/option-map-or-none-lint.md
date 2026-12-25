# `clippy::option_map_or_none` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `Option.map_or(None, f)`, which is more succinctly expressed as `and_then(f)`

## What it does

Checks for usage of `_.map_or(None, _)`.

## Why is this bad?

Readability, this can be written more concisely as
`_.and_then(_)`.

## Known problems

The order of the arguments is not in execution order.

## Example

```rust,no_run
# let opt = Some(1);
opt.map_or(None, |a| Some(a + 1));
```

Use instead:

```rust,no_run
# let opt = Some(1);
opt.and_then(|a| Some(a + 1));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2959).
