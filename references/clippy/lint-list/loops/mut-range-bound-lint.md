# `clippy::mut_range_bound` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: pre 1.29.0.

Message: for loop over a range where one of the bounds is a mutable variable

## What it does

Checks for loops with a range bound that is a mutable variable.

## Why is this bad?

One might think that modifying the mutable variable changes the loop bounds. It doesn't.

## Known problems

False positive when mutation is followed by a `break`, but the `break` is not immediately
after the mutation:

```rust,no_run
let mut x = 5;
for _ in 0..x {
    x += 1; // x is a range bound that is mutated
    ..; // some other expression
    break; // leaves the loop, so mutation is not an issue
}
```

False positive on nested loops ([#6072](https://github.com/rust-lang/rust-clippy/issues/6072))

## Example

```rust,no_run
let mut foo = 42;
for i in 0..foo {
    foo -= 1;
    println!("{i}"); // prints numbers from 0 to 41, not 0 to 21
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L517).
