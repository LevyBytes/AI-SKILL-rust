# `std::fmt::format` function

```rust
#[must_use]
pub fn format(args: Arguments<'_>) -> String
```

`std::fmt::format`, also `alloc::fmt::format`. Stable since 1.0.0.

Takes an [`Arguments`](../../core/fmt/arguments-struct/arguments-struct.md) struct and returns the resulting formatted string.

The [`Arguments`](../../core/fmt/arguments-struct/arguments-struct.md) instance can be created with the [`format_args!`](../../core/macros/format-args-and-const-format-args.md) macro.

## Examples

Basic usage:

```rust
use std::fmt;

let s = fmt::format(format_args!("Hello, {}!", "world"));
assert_eq!(s, "Hello, world!");
```

Please note that using [`format!`](../format-macro.md) might be preferable.
Example:

```rust
let s = format!("Hello, {}!", "world");
assert_eq!(s, "Hello, world!");
```

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs#L651).
