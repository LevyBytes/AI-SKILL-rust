# `clippy::string_add` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: using `x + ..` where x is a `String` instead of `push_str()`

## What it does

Checks for all instances of `x + _` where `x` is of type
`String`, but only if [`string_add_assign`](string-add-assign-lint.md) does *not*
match.

## Why restrict this?

This particular
`Add` implementation is asymmetric (the other operand need not be `String`,
but `x` does), while addition as mathematically defined is symmetric, and
the `String::push_str(_)` function is a perfectly good replacement.
Therefore, some dislike it and wish not to have it in their code.

That said, other people think that string addition, having a long tradition
in other languages is actually fine, which is why we decided to make this
particular lint `allow` by default.

## Example

```rust,no_run
let x = "Hello".to_owned();
x + ", World";
```

Use instead:

```rust,no_run
let mut x = "Hello".to_owned();
x.push_str(", World");
```

Source: [`strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/strings.rs#L35).
