# `std::fmt::Formatter` struct

`std::fmt::Formatter`, also `core::fmt::Formatter`.

```rust
pub struct Formatter<'a> { /* private fields */ }
```

Stable since 1.0.0.

Configuration for formatting.

A `Formatter` represents various options related to formatting. Users do not
construct `Formatter`s directly; a mutable reference to one is passed to
the `fmt` method of all formatting traits, like [`Debug`](../debug-trait/debug-trait.md) and [`Display`](../display-trait.md).

To interact with a `Formatter`, you'll call various methods to change the
various options related to formatting. For examples, please see the
documentation of the methods defined on `Formatter` below.

## Trait implementations

```rust
impl Write for Formatter<'_>
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L561).
