# `clippy::unnecessary_result_map_or_else` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.78.0.

Message: making no use of the "map closure" when calling `.map_or_else(|err| handle_error(err), |n| n)`

## What it does

Checks for usage of `.map_or_else()` "map closure" for `Result` type.

## Why is this bad?

This can be written more concisely by using `unwrap_or_else()`.

## Example

```rust,no_run
# fn handle_error(_: ()) -> u32 { 0 }
let x: Result<u32, ()> = Ok(0);
let y = x.map_or_else(|err| handle_error(err), |n| n);
```

Use instead:

```rust,no_run
# fn handle_error(_: ()) -> u32 { 0 }
let x: Result<u32, ()> = Ok(0);
let y = x.unwrap_or_else(|err| handle_error(err));
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4595).
