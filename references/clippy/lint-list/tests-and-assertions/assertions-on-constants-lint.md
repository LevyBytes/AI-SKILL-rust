# `clippy::assertions_on_constants` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.34.0.

Message: `assert!(true)` / `assert!(false)` will be optimized out by the compiler, and should probably be replaced by a `panic!()` or `unreachable!()`

## What it does

Checks for `assert!(true)` and `assert!(false)` calls.

## Why is this bad?

Will be optimized out by the compiler or should probably be replaced by a
`panic!()` or `unreachable!()`

## Example

```rust,ignore
assert!(false)
assert!(true)
const B: bool = false;
assert!(B)
```

Source: [`assertions_on_constants.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/assertions_on_constants.rs#L13).
