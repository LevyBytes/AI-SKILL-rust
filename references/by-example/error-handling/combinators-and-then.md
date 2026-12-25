# Combinators: `and_then` on `Option`

`map()` was described as a chainable way to simplify `match` statements.
However, using `map()` on a function that returns an `Option<T>` results
in the nested `Option<Option<T>>`. Chaining multiple calls together can
then become confusing. That's where another combinator called `and_then()`,
known in some languages as flatmap, comes in.

`and_then()` calls its function input with the wrapped value and returns the result. If the `Option` is `None`, then it returns `None` instead.

In the following example, `cookable_v3()` results in an `Option<Food>`.
Using `map()` instead of `and_then()` would have given an
`Option<Option<Food>>`, which is an invalid type for `eat()`.

The full example is in [combinators-and-then-example.rs](../../../assets/by-example/combinators-and-then-example.rs), 55 lines. It is marked `editable` upstream.

## See also:

[closures](../functions/closures.md), [`Option`](../../core/option/option-enum/option-enum.md), [`Option::and_then()`](../../core/option/option-enum/and-and-and-then.md#and_then), and [`Option::flatten()`](../../core/option/option-enum/flatten.md)

Source: [`and_then`](https://doc.rust-lang.org/1.100.1/rust-by-example/error/option_unwrap/and_then.html).
