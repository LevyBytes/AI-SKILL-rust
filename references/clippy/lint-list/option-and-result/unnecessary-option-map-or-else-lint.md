# `clippy::unnecessary_option_map_or_else` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.92.0.

Message: making no use of the "map closure" when calling `.map_or_else(|| 2 * k, |n| n)`

## What it does

Checks for usage of `.map_or_else()` "map closure" for `Option` type.

## Why is this bad?

This can be written more concisely by using `unwrap_or_else()`.

## Example

```rust,no_run
let k = 10;
let x: Option<u32> = Some(4);
let y = x.map_or_else(|| 2 * k, |n| n);
```

Use instead:

```rust,no_run
let k = 10;
let x: Option<u32> = Some(4);
let y = x.unwrap_or_else(|| 2 * k);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4570).
