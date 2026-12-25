# `clippy::manual_pop_if` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.96.0.

Message: manual implementation of `pop_if` methods

## What it does

Checks for code to be replaced by `pop_if` methods.

## Why is this bad?

Using `pop_if` is more concise and idiomatic.

## Known issues

When the popped value is assigned or used in an expression,
or when the `if` condition is part of an `else if` branch, the
lint will trigger but will not provide an automatic suggestion.

## Examples

```rust,no_run
# use std::collections::VecDeque;
# let mut vec = vec![1, 2, 3, 4, 5];
# let mut deque: VecDeque<i32> = VecDeque::from([1, 2, 3, 4, 5]);
if vec.last().is_some_and(|x| *x > 5) {
    vec.pop().unwrap();
}
if deque.back().is_some_and(|x| *x > 5) {
    deque.pop_back().unwrap();
}
if deque.front().is_some_and(|x| *x > 5) {
    deque.pop_front().unwrap();
}
```

Use instead:

```rust,no_run
# use std::collections::VecDeque;
# let mut vec = vec![1, 2, 3, 4, 5];
# let mut deque: VecDeque<i32> = VecDeque::from([1, 2, 3, 4, 5]);
vec.pop_if(|x| *x > 5);
deque.pop_back_if(|x| *x > 5);
deque.pop_front_if(|x| *x > 5);
```

Source: [`manual_pop_if.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_pop_if.rs#L18).
