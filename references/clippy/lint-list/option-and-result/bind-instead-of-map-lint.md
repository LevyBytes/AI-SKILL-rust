# `clippy::bind_instead_of_map` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.45.0.

Message: using `Option.and_then(|x| Some(y))`, which is more succinctly expressed as `map(|x| y)`

## What it does

Checks for usage of `_.and_then(|x| Some(y))`, `_.and_then(|x| Ok(y))`
or `_.or_else(|x| Err(y))`.

## Why is this bad?

This can be written more concisely as `_.map(|x| y)` or `_.map_err(|x| y)`.

## Example

```rust,no_run
# fn opt() -> Option<&'static str> { Some("42") }
# fn res() -> Result<&'static str, &'static str> { Ok("42") }
let _ = opt().and_then(|s| Some(s.len()));
let _ = res().and_then(|s| if s.len() == 42 { Ok(10) } else { Ok(20) });
let _ = res().or_else(|s| if s.len() == 42 { Err(10) } else { Err(20) });
```

The correct use would be:

```rust,no_run
# fn opt() -> Option<&'static str> { Some("42") }
# fn res() -> Result<&'static str, &'static str> { Ok("42") }
let _ = opt().map(|s| s.len());
let _ = res().map(|s| if s.len() == 42 { 10 } else { 20 });
let _ = res().map_err(|s| if s.len() == 42 { 10 } else { 20 });
```

## Past names

- `clippy::option_and_then_some`

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L178).
