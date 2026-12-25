# `clippy::needless_raw_strings` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.72.0.

Message: suggests using a string literal when a raw string literal is unnecessary

## What it does

Checks for raw string literals where a string literal can be used instead.

## Why restrict this?

For consistent style by using simpler string literals whenever possible.

However, there are many cases where using a raw string literal is more
idiomatic than a string literal, so it's opt-in.

## Example

```rust,no_run
let r = r"Hello, world!";
```

Use instead:

```rust,no_run
let r = "Hello, world!";
```

Source: [`raw_strings.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/raw_strings.rs#L34).
