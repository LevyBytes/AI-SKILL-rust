# `Arguments`: `from_str`

```rust
pub const fn from_str(s: &'static str) -> Arguments<'a>
```

`impl<'a> Arguments<'a>`. Nightly-only: `fmt_arguments_from_str`.

Create a `fmt::Arguments` object for a single static string.

Formatting this `fmt::Arguments` will just produce the string as-is.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L815).
