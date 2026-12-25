# Wrapping errors in an enum

An alternative to boxing errors is to wrap them in your own error type.

The full example is in [wrapping-errors-example.rs](../../../assets/by-example/wrapping-errors-example.rs), 79 lines. It is marked `editable` upstream.

This adds a bit more boilerplate for handling errors and might not be needed in
all applications. There are some libraries that can take care of the boilerplate
for you.

## See also:

[`From::from`](../../core/convert/from-trait/from-trait-and-method.md) and [`Enums`](../custom-types/enums.md)

[`Crates for handling errors`](https://crates.io/keywords/error-handling)

Source: [`wrap_error`](https://doc.rust-lang.org/1.100.1/rust-by-example/error/multiple_error_types/wrap_error.html).
