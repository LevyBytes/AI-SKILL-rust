# `std::fmt::Arguments` struct

`std::fmt::Arguments`, also `core::fmt::Arguments`.

```rust
pub struct Arguments<'a> { /* private fields */ }
```

Stable since 1.0.0.

This structure represents a safely precompiled version of a format string
and its arguments. This cannot be generated at runtime because it cannot
safely be done, so no constructors are given and the fields are private
to prevent modification.

The [`format_args!`](../../macros/format-args-and-const-format-args.md#format_args) macro will safely create an instance of this structure.
The macro validates the format string at compile-time so usage of the
[`write()`](../write-function.md) and [`format()`](../../../alloc/fmt/format-function.md) functions can be safely performed.

You can use the `Arguments<'a>` that [`format_args!`](../../macros/format-args-and-const-format-args.md#format_args) returns in `Debug`
and `Display` contexts as seen below. The example also shows that `Debug`
and `Display` format to the same thing: the interpolated format string
in `format_args!`.

```rust
let debug = format!("{:?}", format_args!("{} foo {:?}", 1, 2));
let display = format!("{}", format_args!("{} foo {:?}", 1, 2));
assert_eq!("1 foo 2", display);
assert_eq!(display, debug);
```

## Trait implementations

```rust
impl<'a> Copy for Arguments<'a>
impl<'a> Clone for Arguments<'a>
impl !Send for Arguments<'_>
impl !Sync for Arguments<'_>
impl Debug for Arguments<'_>
impl Display for Arguments<'_>
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L716).
