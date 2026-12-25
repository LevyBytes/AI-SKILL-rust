# `clippy::needless_question_mark` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.51.0.

Message: using `Ok(x?)` or `Some(x?)` where `x` would be equivalent

## What it does

Suggests replacing `Ok(x?)` or `Some(x?)` with `x` in return positions where the `?` operator
is not needed to convert the type of `x`.

## Why is this bad?

There's no reason to use `?` to short-circuit when execution of the body will end there anyway.

## Example

```rust,no_run
# use std::num::ParseIntError;
fn f(s: &str) -> Option<usize> {
    Some(s.find('x')?)
}

fn g(s: &str) -> Result<usize, ParseIntError> {
    Ok(s.parse()?)
}
```

Use instead:

```rust,no_run
# use std::num::ParseIntError;
fn f(s: &str) -> Option<usize> {
    s.find('x')
}

fn g(s: &str) -> Result<usize, ParseIntError> {
    s.parse()
}
```

Source: [`needless_question_mark.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_question_mark.rs#L9).
