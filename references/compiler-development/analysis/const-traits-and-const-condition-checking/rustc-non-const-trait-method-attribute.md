# Const traits: the `#[rustc_non_const_trait_method]` attribute

## More on const traits

To be expanded later.

### The `#[rustc_non_const_trait_method]` attribute

This is intended for internal (standard library) usage only.
With this attribute applied to a trait method, the compiler will not check the default body of this
method for ability to run in compile time.
Users of the trait will also not be allowed to use this trait method in const contexts.
This attribute is primarily
used for constifying large traits such as `Iterator` without having to make all
its methods `const` at the same time.

This attribute should not be present while stabilizing the trait as `const`.

Source: [`effects`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/effects.md#more-on-const-traits).
