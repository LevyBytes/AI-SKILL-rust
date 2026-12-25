# `clippy::flat_map_option` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.53.0.

Message: used `flat_map` where `filter_map` could be used instead

## What it does

Checks for usage of `Iterator::flat_map()` where `filter_map()` could be
used instead.

## Why is this bad?

`filter_map()` is known to always produce 0 or 1 output items per input item,
rather than however many the inner iterator type produces.
Therefore, it maintains the upper bound in `Iterator::size_hint()`,
and communicates to the reader that the input items are not being expanded into
multiple output items without their having to notice that the mapping function
returns an `Option`.

## Example

```rust,no_run
let nums: Vec<i32> = ["1", "2", "whee!"].iter().flat_map(|x| x.parse().ok()).collect();
```

Use instead:

```rust,no_run
let nums: Vec<i32> = ["1", "2", "whee!"].iter().filter_map(|x| x.parse().ok()).collect();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L901).
