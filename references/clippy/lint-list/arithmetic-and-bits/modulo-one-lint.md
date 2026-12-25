# `clippy::modulo_one` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: taking an integer modulo +/-1, which can either panic/overflow or always returns 0

## What it does

Checks for getting the remainder of integer division by one or minus
one.

## Why is this bad?

The result for a divisor of one can only ever be zero; for
minus one it can cause panic/overflow (if the left operand is the minimal value of
the respective integer type) or results in zero. No one will write such code
deliberately, unless trying to win an Underhanded Rust Contest. Even for that
contest, it's probably a bad idea. Use something more underhanded.

## Example

```rust,no_run
# let x = 1;
let a = x % 1;
let a = x % -1;
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L831).
