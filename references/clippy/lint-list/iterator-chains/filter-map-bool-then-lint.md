# `clippy::filter_map_bool_then` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.73.0.

Message: checks for usage of `bool::then` in `Iterator::filter_map`

## What it does

Checks for usage of `bool::then` in `Iterator::filter_map`.

## Why is this bad?

This can be written with `filter` then `map` instead, which would reduce nesting and
separates the filtering from the transformation phase. This comes with no cost to
performance and is just cleaner.

## Limitations

Does not lint `bool::then_some`, as it eagerly evaluates its arguments rather than lazily.
This can create differing behavior, so better safe than sorry.

## Example

```rust,no_run
# fn really_expensive_fn(i: i32) -> i32 { i }
# let v = vec![];
_ = v.into_iter().filter_map(|i| (i % 2 == 0).then(|| really_expensive_fn(i)));
```

Use instead:

```rust,no_run
# fn really_expensive_fn(i: i32) -> i32 { i }
# let v = vec![];
_ = v.into_iter().filter(|i| i % 2 == 0).map(|i| really_expensive_fn(i));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L776).
