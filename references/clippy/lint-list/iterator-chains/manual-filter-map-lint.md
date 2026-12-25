# `clippy::manual_filter_map` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.51.0.

Message: using `_.filter(_).map(_)` in a way that can be written more simply as `filter_map(_)`

## What it does

Checks for usage of `_.filter(_).map(_)` that can be written more simply
as `filter_map(_)`.

## Why is this bad?

Redundant code in the `filter` and `map` operations is poor style and
less performant.

## Example

```rust,no_run
(0_i32..10)
    .filter(|n| n.checked_add(1).is_some())
    .map(|n| n.checked_add(1).unwrap());
```

Use instead:

```rust,no_run
(0_i32..10).filter_map(|n| n.checked_add(1));
```

## Past names

- `clippy::filter_map`

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1852).
