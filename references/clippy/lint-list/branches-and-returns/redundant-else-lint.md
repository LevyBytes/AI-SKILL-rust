# `clippy::redundant_else` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.50.0.

Message: `else` branch that can be removed without changing semantics

## What it does

Checks for `else` blocks that can be removed without changing semantics.

## Why is this bad?

The `else` block adds unnecessary indentation and verbosity.

## Known problems

Some may prefer to keep the `else` block for clarity.

## Example

```rust,no_run
fn my_func(count: u32) {
    if count == 0 {
        print!("Nothing to do");
        return;
    } else {
        print!("Moving on...");
    }
}
```

Use instead:

```rust,no_run
fn my_func(count: u32) {
    if count == 0 {
        print!("Nothing to do");
        return;
    }
    print!("Moving on...");
}
```

Source: [`redundant_else.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_else.rs#L10).
