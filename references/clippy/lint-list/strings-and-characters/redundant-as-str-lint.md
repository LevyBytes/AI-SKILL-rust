# `clippy::redundant_as_str` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.74.0.

Message: `as_str` used to call a method on `str` that is also available on `String`

## What it does

Checks for usage of `as_str()` on a `String` chained with a method available on the `String` itself.

## Why is this bad?

The `as_str()` conversion is pointless and can be removed for simplicity and cleanliness.

## Example

```rust,no_run
let owned_string = "This is a string".to_owned();
owned_string.as_str().as_bytes()
# ;
```

Use instead:

```rust,no_run
let owned_string = "This is a string".to_owned();
owned_string.as_bytes()
# ;
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3309).
