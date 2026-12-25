# `closure_returning_async_block` lint (allowed by default)

The `closure_returning_async_block` lint detects cases where users
write a closure that returns an async block.

## Example

```rust
#![warn(closure_returning_async_block)]
let c = |x: &str| async {};
```

This will produce:

```text
warning: closure returning async block can be made into an async closure
 --> lint_example.rs:3:9
  |
3 | let c = |x: &str| async {};
  |         ^^^^^^^^^ ----- this async block can be removed, and the closure can be turned into an async closure
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![warn(closure_returning_async_block)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: turn this into an async closure
  |
3 - let c = |x: &str| async {};
3 + let c = async |x: &str| {};
  |
```

## Explanation

Using an async closure is preferable over a closure that returns an
async block, since async closures are less restrictive in how its
captures are allowed to be used.

For example, this code does not work with a closure returning an async
block:

```rust,compile_fail
async fn callback(x: &str) {}

let captured_str = String::new();
let c = move || async {
    callback(&captured_str).await;
};
```

But it does work with async closures:

```rust
async fn callback(x: &str) {}

let captured_str = String::new();
let c = async move || {
    callback(&captured_str).await;
};
```

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#closure-returning-async-block).
