# `Box`ing errors as `Box<dyn Error>`

A way to write simple code while preserving the original errors is to [`Box`](../../alloc/boxed/box-struct/box-struct.md)
them.  The drawback is that the underlying error type is only known at runtime and not
[statically determined](../../book/object-oriented-programming-features/performing-dynamic-dispatch.md).

The stdlib helps in boxing our errors by having `Box` implement conversion from
any type that implements the `Error` trait into the trait object `Box<Error>`,
via [`From`](../../core/convert/from-trait/from-trait-and-method.md).

The full example is in [boxing-errors-example.rs](../../../assets/by-example/boxing-errors-example.rs), 43 lines. It is marked `editable` upstream.

## See also:

[Dynamic dispatch](../../book/object-oriented-programming-features/performing-dynamic-dispatch.md) and [`Error` trait](../../core/error/error-trait/error-trait.md)

Source: [`boxing_errors`](https://doc.rust-lang.org/1.100.1/rust-by-example/error/multiple_error_types/boxing_errors.html).
