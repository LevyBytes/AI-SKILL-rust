# `std::fmt::Debug` trait, its derive macro and format stability

## `std::fmt::Debug` trait

```rust
pub trait Debug: PointeeSized
```

`std::fmt::Debug`, also `core::fmt::Debug`.

Stable since 1.0.0.

`?` formatting.

`Debug` should format the output in a programmer-facing, debugging context.

Generally speaking, you should just `derive` a `Debug` implementation.

When used with the alternate format specifier `#?`, the output is pretty-printed.

For more information on formatters, see [the module-level documentation](../../../alloc/fmt/module-and-basic-usage.md).

This trait can be used with `#[derive]` if all fields implement `Debug`. When
`derive`d for structs, it will use the name of the `struct`, then `{`, then a
comma-separated list of each field's name and `Debug` value, then `}`. For
`enum`s, it will use the name of the variant and, if applicable, `(`, then the
`Debug` values of the fields, then `)`.

## Stability

Derived `Debug` formats are not stable, and so may change with future Rust
versions. Additionally, `Debug` implementations of types provided by the
standard library (`std`, `core`, `alloc`, etc.) are not stable, and
may also change with future Rust versions.

## `#[derive(Debug)]`

```rust
#[derive(Debug)]
```

`core::fmt::Debug`. Stable since 1.38.0.

Derive macro generating an impl of the trait `Debug`.

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1053).
