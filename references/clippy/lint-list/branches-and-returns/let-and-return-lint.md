# `clippy::let_and_return` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: creating a let-binding and then immediately returning it like `let x = expr; x` at the end of a block

## What it does

Checks for `let`-bindings, which are subsequently
returned.

## Why is this bad?

It is just extraneous code. Remove it to make your code
more rusty.

## Known problems

In the case of some temporaries, e.g. locks, eliding the variable binding could lead
to deadlocks. See [this issue](https://github.com/rust-lang/rust/issues/37612).
This could become relevant if the code is later changed to use the code that would have been
bound without first assigning it to a let-binding.

## Example

```rust,no_run
fn foo() -> String {
    let x = String::new();
    x
}
```

instead, use

```rust,no_run
fn foo() -> String {
    String::new()
}
```

Source: [`returns/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/returns/mod.rs#L11).
