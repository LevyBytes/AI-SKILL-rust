# `Option`: the `?` operator

## The question mark operator, `?`

Similar to the [`Result`](../result/result-enum/result-enum.md) type, when writing code that calls many functions that return the
[`Option`](option-enum/option-enum.md) type, handling `Some`/`None` can be tedious. The question mark
operator, [`?`](../ops/early-return/try-trait/try-trait.md), hides some of the boilerplate of propagating values
up the call stack.

It replaces this:

```rust
# #![allow(dead_code)]
fn add_last_numbers(stack: &mut Vec<i32>) -> Option<i32> {
    let a = stack.pop();
    let b = stack.pop();

    match (a, b) {
        (Some(x), Some(y)) => Some(x + y),
        _ => None,
    }
}

```

With this:

```rust
# #![allow(dead_code)]
fn add_last_numbers(stack: &mut Vec<i32>) -> Option<i32> {
    Some(stack.pop()? + stack.pop()?)
}
```

*It's much nicer!*

Ending the expression with [`?`](../ops/early-return/try-trait/try-trait.md) will result in the [`Some`](option-enum/option-enum.md)'s unwrapped value, unless the
result is [`None`](option-enum/option-enum.md), in which case [`None`](option-enum/option-enum.md) is returned early from the enclosing function.

[`?`](../ops/early-return/try-trait/try-trait.md) can be used in functions that return [`Option`](option-enum/option-enum.md) because of the
early return of [`None`](option-enum/option-enum.md) that it provides.

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
