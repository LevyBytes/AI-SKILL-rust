# `clippy::impl_trait_in_params` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.69.0.

Message: `impl Trait` is used in the function's parameters

## What it does

Lints when `impl Trait` is being used in a function's parameters.

## Why restrict this?

Turbofish syntax (`::<>`) cannot be used to specify the type of an `impl Trait` parameter,
making `impl Trait` less powerful. Readability may also be a factor.

## Example

```rust,no_run
trait MyTrait {}
fn foo(a: impl MyTrait) {
	// [...]
}
```

Use instead:

```rust,no_run
trait MyTrait {}
fn foo<T: MyTrait>(a: T) {
	// [...]
}
```

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L76).
