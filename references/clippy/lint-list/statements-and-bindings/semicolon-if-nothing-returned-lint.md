# `clippy::semicolon_if_nothing_returned` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.52.0.

Message: add a semicolon if nothing is returned

## What it does

Looks for blocks of expressions and fires if the last expression returns
`()` but is not followed by a semicolon.

## Why is this bad?

The semicolon might be optional but when extending the block with new
code, it doesn't require a change in previous last line.

## Example

```rust,no_run
fn main() {
    println!("Hello world")
}
```

Use instead:

```rust,no_run
fn main() {
    println!("Hello world");
}
```

Source: [`semicolon_if_nothing_returned.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/semicolon_if_nothing_returned.rs#L9).
