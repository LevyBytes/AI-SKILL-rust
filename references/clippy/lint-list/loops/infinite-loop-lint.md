# `clippy::infinite_loop` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.76.0.

Message: possibly unintended infinite loop

## What it does

Checks for infinite loops in a function where the return type is not `!`
and lint accordingly.

## Why restrict this?

Making the return type `!` serves as documentation that the function does not return.
If the function is not intended to loop infinitely, then this lint may detect a bug.

## Example

```rust,no_run,ignore
fn run_forever() {
    loop {
        // do something
    }
}
```

If infinite loops are as intended:

```rust,no_run,ignore
fn run_forever() -> ! {
    loop {
        // do something
    }
}
```

Otherwise add a `break` or `return` condition:

```rust,no_run,ignore
fn run_forever() {
    loop {
        // do something
        if condition {
            break;
        }
    }
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L268).
