# `clippy::match_overlapping_arm` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: a `match` with overlapping arms

## What it does

Checks for overlapping match arms.

## Why is this bad?

It is likely to be an error and if not, makes the code
less obvious.

## Example

```rust,no_run
let x = 5;
match x {
    1..=10 => println!("1 ... 10"),
    5..=15 => println!("5 ... 15"),
    _ => (),
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L366).
