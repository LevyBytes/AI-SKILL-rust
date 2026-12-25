# `clippy::unnecessary_filter_map` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.31.0.

Message: using `filter_map` when a more succinct alternative exists

## What it does

Checks for `filter_map` calls that could be replaced by `filter` or `map`.
More specifically it checks if the closure provided is only performing one of the
filter or map operations and suggests the appropriate option.

## Why is this bad?

Complexity. The intent is also clearer if only a single
operation is being performed.

## Example

```rust,no_run
let _ = (0..3).filter_map(|x| if x > 2 { Some(x) } else { None });

// As there is no transformation of the argument this could be written as:
let _ = (0..3).filter(|&x| x > 2);
```

```rust,no_run
let _ = (0..4).filter_map(|x| Some(x + 1));

// As there is no conditional check on the argument this could be written as:
let _ = (0..4).map(|x| x + 1);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4263).
