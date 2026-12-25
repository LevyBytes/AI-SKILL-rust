# `clippy::infallible_destructuring_match` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: a `match` statement with a single infallible arm instead of a `let`

## What it does

Checks for matches being used to destructure a single-variant enum
or tuple struct where a `let` will suffice.

## Why is this bad?

Just readability – `let` doesn't nest, whereas a `match` does.

## Example

```rust,no_run
enum Wrapper {
    Data(i32),
}

let wrapper = Wrapper::Data(42);

let data = match wrapper {
    Wrapper::Data(i) => i,
};
```

The correct use would be:

```rust,no_run
enum Wrapper {
    Data(i32),
}

let wrapper = Wrapper::Data(42);
let Wrapper::Data(data) = wrapper;
```

Source: [`matches/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/matches/mod.rs#L76).
