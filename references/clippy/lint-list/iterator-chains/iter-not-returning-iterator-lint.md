# `clippy::iter_not_returning_iterator` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.57.0.

Message: methods named `iter` or `iter_mut` that do not return an `Iterator`

## What it does

Detects methods named `iter` or `iter_mut` that do not have a return type that implements `Iterator`.

## Why is this bad?

Methods named `iter` or `iter_mut` conventionally return an `Iterator`.

## Example

```rust,no_run
// `String` does not implement `Iterator`
struct Data {}
impl Data {
    fn iter(&self) -> String {
        todo!()
    }
}
```

Use instead:

```rust,no_run
use std::str::Chars;
struct Data {}
impl Data {
    fn iter(&self) -> Chars<'static> {
        todo!()
    }
}
```

Source: [`iter_not_returning_iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/iter_not_returning_iterator.rs#L9).
