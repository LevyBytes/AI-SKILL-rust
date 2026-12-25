# `format_args!` and `const_format_args!` macros

## `format_args!`

```rust
macro_rules! format_args {
    ($fmt:expr) => { ... };
    ($fmt:expr, $($args:tt)*) => { ... };
}
```

`std::format_args`, also `core::format_args`. Stable since 1.0.0.

Constructs parameters for the other string-formatting macros.

This macro functions by taking a formatting string literal containing
`{}` for each additional argument passed. `format_args!` prepares the
additional parameters to ensure the output can be interpreted as a string
and canonicalizes the arguments into a single type. Any value that implements
the [`Display`](../fmt/display-trait.md) trait can be passed to `format_args!`, as can any
[`Debug`](../fmt/debug-trait/debug-trait.md) implementation be passed to a `{:?}` within the formatting string.

This macro produces a value of type [`fmt::Arguments`](../fmt/arguments-struct/arguments-struct.md). This value can be
passed to the macros within [`std::fmt`](../../alloc/fmt/module-and-basic-usage.md) for performing useful redirection.
All other formatting macros ([`format!`](../../alloc/format-macro.md), [`write!`](write-macro.md), [`println!`](../../std/macros/println-macro.md), etc) are
proxied through this one. `format_args!`, unlike its derived macros, avoids
heap allocations.

You can use the [`fmt::Arguments`](../fmt/arguments-struct/arguments-struct.md) value that `format_args!` returns
in `Debug` and `Display` contexts as seen below. The example also shows
that `Debug` and `Display` format to the same thing: the interpolated
format string in `format_args!`.

```rust
let args = format_args!("{} foo {:?}", 1, 2);
let debug = format!("{args:?}");
let display = format!("{args}");
assert_eq!("1 foo 2", display);
assert_eq!(display, debug);
```

See [the formatting documentation in `std::fmt`](../../alloc/fmt/module-and-basic-usage.md)
for details of the macro argument syntax, and further information.

### Examples

```rust
use std::fmt;

let s = fmt::format(format_args!("hello {}", "world"));
assert_eq!(s, format!("hello {}", "world"));
```

### Argument lifetimes

Except when no formatting arguments are used,
the produced `fmt::Arguments` value borrows temporary values.
To allow it to be stored for later use, the arguments' lifetimes, as well as those of
temporaries they borrow, may be [extended](../../language/type-system/destructors/temporary-lifetime-extension-and-promotion.md#temporary-lifetime-extension) when `format_args!` appears in the initializer
expression of a `let` statement. The syntactic rules used to determine when temporaries'
lifetimes are extended are documented in the [Reference](../../language/type-system/destructors/extending-expressions-with-examples.md#extending-based-on-expressions).

## `const_format_args!`

```rust
macro_rules! const_format_args {
    ($fmt:expr) => { ... };
    ($fmt:expr, $($args:tt)*) => { ... };
}
```

`std::const_format_args`, also `core::const_format_args`. Nightly-only: `const_format_args`.

Same as [`format_args`](#format_args), but can be used in some const contexts.

This macro is used by the panic macros for the `const_panic` feature.

This macro will be removed once `format_args` is allowed in const contexts.

Source: [`macros`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/macros/mod.rs#L1004).
