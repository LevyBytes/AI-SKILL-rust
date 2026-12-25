# Combinators: `map` on `Option`

`match` is a valid method for handling `Option`s. However, you may
eventually find heavy usage tedious, especially with operations only valid
with an input. In these cases, [combinators](../../language/appendices/glossary/expression-statement-scrutinee-and-turbofish.md#combinator) can be used to
manage control flow in a modular fashion.

`Option` has a built in method called `map()`, a combinator for the simple
mapping of `Some -> Some` and `None -> None`. Multiple `map()` calls can be
chained together for even more flexibility.

In the following example, `process()` replaces all functions previous
to it while staying compact.

The full example is in [combinators-map-example.rs](../../../assets/by-example/combinators-map-example.rs), 61 lines. It is marked `editable` upstream.

## See also:

[closures](../functions/closures.md), [`Option`](../../core/option/option-enum/option-enum.md), [`Option::map()`](../../core/option/option-enum/map.md)

Source: [`map`](https://doc.rust-lang.org/1.100.1/rust-by-example/error/option_unwrap/map.html).
