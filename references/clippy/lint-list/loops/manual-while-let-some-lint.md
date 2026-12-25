# `clippy::manual_while_let_some` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.71.0.

Message: checking for emptiness of a `Vec` in the loop condition and popping an element in the body

## What it does

Looks for loops that check for emptiness of a `Vec` in the condition and pop an element
in the body as a separate operation.

## Why is this bad?

Such loops can be written in a more idiomatic way by using a while-let loop and directly
pattern matching on the return value of `Vec::pop()`.

## Example

```rust,no_run
let mut numbers = vec![1, 2, 3, 4, 5];
while !numbers.is_empty() {
    let number = numbers.pop().unwrap();
    // use `number`
}
```

Use instead:

```rust,no_run
let mut numbers = vec![1, 2, 3, 4, 5];
while let Some(number) = numbers.pop() {
    // use `number`
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L451).
