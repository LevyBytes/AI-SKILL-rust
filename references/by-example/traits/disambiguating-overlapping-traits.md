# Disambiguating overlapping traits with `<Form as Trait>::get`

A type can implement many different traits. What if two traits both require
the same name for a function? For example, many traits might have a method
named `get()`. They might even have different return types!

Good news: because each trait implementation gets its own `impl` block, it's
clear which trait's `get` method you're implementing.

What about when it comes time to _call_ those methods? To disambiguate between
them, we have to use Fully Qualified Syntax.

The full example is in [disambiguating-overlapping-traits-example.rs](../../../assets/by-example/disambiguating-overlapping-traits-example.rs), 44 lines. It is marked `editable` upstream.

## See also:

[The Rust Programming Language chapter on Fully Qualified syntax](../../book/advanced-features/advanced-traits/two-traits-and-a-type-with-the-same-method-name.md)

Source: [`disambiguating`](https://doc.rust-lang.org/1.100.1/rust-by-example/trait/disambiguating.html).
