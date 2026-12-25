# `clippy::match_bool` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: a `match` on a boolean expression instead of an `if..else` block

## What it does

Checks for matches where match expression is a `bool`. It
suggests to replace the expression with an `if...else` block.

## Why is this bad?

It makes the code less readable.

## Example

```rust,no_run
# fn foo() {}
# fn bar() {}
let condition: bool = true;
match condition {
    true => foo(),
    false => bar(),
}
```

Use if/else instead:

```rust,no_run
# fn foo() {}
# fn bar() {}
let condition: bool = true;
if condition {
    foo();
} else {
    bar();
}
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L292).
