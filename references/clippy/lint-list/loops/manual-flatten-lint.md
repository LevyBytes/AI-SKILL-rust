# `clippy::manual_flatten` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.52.0.

Message: for loops over `Option`s or `Result`s with a single expression can be simplified

## What it does

Checks for unnecessary `if let` usage in a for loop
where only the `Some` or `Ok` variant of the iterator element is used.

## Why is this bad?

It is verbose and can be simplified
by first calling the `flatten` method on the `Iterator`.

## Example

```rust,no_run
let x = vec![Some(1), Some(2), Some(3)];
for n in x {
    if let Some(n) = n {
        println!("{}", n);
    }
}
```

Use instead:

```rust,no_run
let x = vec![Some(1), Some(2), Some(3)];
for n in x.into_iter().flatten() {
    println!("{}", n);
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L365).
