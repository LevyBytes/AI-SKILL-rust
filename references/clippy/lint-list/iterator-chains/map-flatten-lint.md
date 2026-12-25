# `clippy::map_flatten` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.31.0.

Message: using combinations of `flatten` and `map` which can usually be written as a single method call

## What it does

Checks for usage of `_.map(_).flatten(_)` on `Iterator`, `Option`, and `Result`.

## Why is this bad?

Readability. This can be written more concisely with `Iterator::flat_map`, `Option::and_then`, and
`Result::and_then`.

## Example

```rust,no_run
let vec = vec![vec![1]];
vec.iter().map(|x| x.iter()).flatten();

let opt = Some(5);
opt.map(|x| Some(x * 2)).flatten();

let res: Result<i32, String> = Ok(5);
res.map(|x| Ok(x * 2)).flatten();
```

Use instead:

```rust,no_run
let vec = vec![vec![1]];
vec.iter().flat_map(|x| x.iter());

let opt = Some(5);
opt.and_then(|x| Some(x * 2));

let res: Result<i32, String> = Ok(5);
res.and_then(|x| Ok(x * 2));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2361).
