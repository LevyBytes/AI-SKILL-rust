# `clippy::read_line_without_trim` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.73.0.

Message: calling `Stdin::read_line`, then trying to parse it without first trimming

## What it does

Looks for calls to [`Stdin::read_line`] to read a line from the standard input
into a string, then later attempting to use that string for an operation that will never
work for strings with a trailing newline character in it (e.g. parsing into a `i32`).

## Why is this bad?

The operation will always fail at runtime no matter what the user enters, thus
making it a useless operation.

## Example

```rust,ignore
let mut input = String::new();
std::io::stdin().read_line(&mut input).expect("Failed to read a line");
let num: i32 = input.parse().expect("Not a number!");
assert_eq!(num, 42); // we never even get here!
```

Use instead:

```rust,ignore
let mut input = String::new();
std::io::stdin().read_line(&mut input).expect("Failed to read a line");
let num: i32 = input.trim_end().parse().expect("Not a number!");
//                  ^^^^^^^^^^^ remove the trailing newline
assert_eq!(num, 42);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3247).
