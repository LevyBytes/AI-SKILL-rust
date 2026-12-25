# `Arguments`: `as_str`

```rust
#[must_use]
pub const fn as_str(&self) -> Option<&'static str>
```

`impl<'a> Arguments<'a>`. Stable since 1.52.0; const since 1.84.0.

Gets the formatted string, if it has no arguments to be formatted at runtime.

This can be used to avoid allocations in some cases.

## Guarantees

For `format_args!("just a literal")`, this function is guaranteed to
return `Some("just a literal")`.

For most cases with placeholders, this function will return `None`.

However, the compiler may perform optimizations that can cause this
function to return `Some(_)` even if the format string contains
placeholders. For example, `format_args!("Hello, {}!", "world")` may be
optimized to `format_args!("Hello, world!")`, such that `as_str()`
returns `Some("Hello, world!")`.

The behavior for anything but the trivial case (without placeholders)
is not guaranteed, and should not be relied upon for anything other
than optimization.

## Examples

```rust
use std::fmt::Arguments;

fn write_str(_: &str) { /* ... */ }

fn write_fmt(args: &Arguments<'_>) {
    if let Some(s) = args.as_str() {
        write_str(s)
    } else {
        write_str(&args.to_string());
    }
}
```

```rust
assert_eq!(format_args!("hello").as_str(), Some("hello"));
assert_eq!(format_args!("").as_str(), Some(""));
assert_eq!(format_args!("{:?}", std::env::current_dir()).as_str(), None);
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L871).
