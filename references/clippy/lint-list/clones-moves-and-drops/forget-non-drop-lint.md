# `clippy::forget_non_drop` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.62.0.

Message: call to `std::mem::forget` with a value which does not implement `Drop`

## What it does

Checks for calls to `std::mem::forget` with a value that does not implement `Drop`.

## Why is this bad?

Calling `std::mem::forget` is no different than dropping such a type. A different value may
have been intended.

## Example

```rust,no_run
struct Foo;
let x = Foo;
std::mem::forget(x);
```

Source: [`drop_forget_ref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/drop_forget_ref.rs#L31).
