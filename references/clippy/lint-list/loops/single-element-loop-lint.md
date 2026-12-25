# `clippy::single_element_loop` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.49.0.

Message: there is no reason to have a single element loop

## What it does

Checks whether a for loop has a single element.

## Why is this bad?

There is no reason to have a loop of a
single element.

## Example

```rust,no_run
let item1 = 2;
for item in &[item1] {
    println!("{}", item);
}
```

Use instead:

```rust,no_run
let item1 = 2;
let item = &item1;
println!("{}", item);
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L642).
