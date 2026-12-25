# `?` on `Result`

Chaining results using match can get pretty untidy; luckily, the `?` operator
can be used to make things pretty again. `?` is used at the end of an expression
returning a `Result`, and is equivalent to a match expression, where the
`Err(err)` branch expands to an early `return Err(From::from(err))`, and the `Ok(ok)`
branch expands to an `ok` expression.

The full example is in [the-question-mark-operator-example.rs](../../../assets/by-example/the-question-mark-operator-example.rs), 63 lines. It is marked `editable,ignore,mdbook-runnable` upstream.

Be sure to check the [documentation](../../core/result/result-module.md),
as there are many methods to map/compose `Result`.

Source: [`question_mark`](https://doc.rust-lang.org/1.100.1/rust-by-example/std/result/question_mark.html).
