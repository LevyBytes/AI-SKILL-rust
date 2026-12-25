# `clippy::panicking_unwrap` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: checks for calls of `unwrap[_err]()` that will always fail

## What it does

Checks for calls of `unwrap[_err]()` that will always fail.

## Why is this bad?

If panicking is desired, an explicit `panic!()` should be used.

## Known problems

This lint only checks `if` conditions not assignments.
So something like `let x: Option<()> = None; x.unwrap();` will not be recognized.

## Example

```rust,no_run
# let option = Some(0);
# fn do_something_with(_x: usize) {}
if option.is_none() {
    do_something_with(option.unwrap())
}
```

This code will always panic. The if condition should probably be inverted.

Source: [`unwrap.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unwrap.rs#L24).
