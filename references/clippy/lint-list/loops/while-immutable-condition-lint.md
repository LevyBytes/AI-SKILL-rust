# `clippy::while_immutable_condition` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: variables used within while expression are not mutated in the body

## What it does

Checks whether variables used within while loop condition
can be (and are) mutated in the body.

## Why is this bad?

If the condition is unchanged, entering the body of the loop
will lead to an infinite loop.

## Known problems

If the `while`-loop is in a closure, the check for mutation of the
condition variables in the body can cause false negatives. For example when only `Upvar` `a` is
in the condition and only `Upvar` `b` gets mutated in the body, the lint will not trigger.

## Example

```rust,no_run
let i = 0;
while i > 10 {
    println!("let me loop forever!");
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L730).
