# `clippy::needless_splitn` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.59.0.

Message: usages of `str::splitn` that can be replaced with `str::split`

## What it does

Checks for usage of `str::splitn` (or `str::rsplitn`) where using `str::split` would be the same.

## Why is this bad?

The function `split` is simpler and there is no performance difference in these cases, considering
that both functions return a lazy iterator.

## Example

```rust,no_run
let str = "key=value=add";
let _ = str.splitn(3, '=').next().unwrap();
```

Use instead:

```rust,no_run
let str = "key=value=add";
let _ = str.split('=').next().unwrap();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2704).
