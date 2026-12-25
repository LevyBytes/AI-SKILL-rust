# `clippy::result_map_or_into_option` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.44.0.

Message: using `Result.map_or(None, Some)`, which is more succinctly expressed as `ok()`

## What it does

Checks for usage of `_.map_or(None, Some)`.

## Why is this bad?

Readability, this can be written more concisely as
`_.ok()`.

## Example

```rust,no_run
# let r: Result<u32, &str> = Ok(1);
assert_eq!(Some(1), r.map_or(None, Some));
```

Use instead:

```rust,no_run
# let r: Result<u32, &str> = Ok(1);
assert_eq!(Some(1), r.ok());
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3415).
