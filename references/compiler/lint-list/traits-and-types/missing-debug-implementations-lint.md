# `missing_debug_implementations` lint (allowed by default)

The `missing_debug_implementations` lint detects missing
implementations of [`fmt::Debug`](../../../core/fmt/debug-trait/debug-trait.md) for public types.

## Example

```rust,compile_fail
#![deny(missing_debug_implementations)]
pub struct Foo;
# fn main() {}
```

This will produce:

```text
error: type does not implement `Debug`; consider adding `#[derive(Debug)]` or a manual implementation
 --> lint_example.rs:2:1
  |
2 | pub struct Foo;
  | ^^^^^^^^^^^^^^^
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(missing_debug_implementations)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

Having a `Debug` implementation on all types can assist with
debugging, as it provides a convenient way to format and display a
value. Using the `#[derive(Debug)]` attribute will automatically
generate a typical implementation, or a custom implementation can be
added by manually implementing the `Debug` trait.

This lint is "allow" by default because adding `Debug` to all types can
have a negative impact on compile time and code size. It also requires
boilerplate to be added to every type, which can be an impediment.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#missing-debug-implementations).
