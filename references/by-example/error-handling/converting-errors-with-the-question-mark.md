# Other uses of `?`: converting errors with `From`

Notice in the previous example that our immediate reaction to calling
`parse` is to `map` the error from a library error into a boxed
error:

```rust,ignore
.and_then(|s| s.parse::<i32>())
    .map_err(|e| e.into())
```

Since this is a simple and common operation, it would be convenient if it
could be elided. Alas, because `and_then` is not sufficiently flexible, it
cannot. However, we can instead use `?`.

`?` was previously explained as either `unwrap` or `return Err(err)`.
This is only mostly true. It actually means `unwrap` or
`return Err(From::from(err))`. Since `From::from` is a conversion utility
between different types, this means that if you `?` where the error is
convertible to the return type, it will convert automatically.

Here, we rewrite the previous example using `?`. As a result, the
`map_err` will go away when `From::from` is implemented for our error type:

The full example is in [converting-errors-with-the-question-mark-example.rs](../../../assets/by-example/converting-errors-with-the-question-mark-example.rs), 41 lines. It is marked `editable` upstream.

This is actually fairly clean now. Compared with the original `panic`, it
is very similar to replacing the `unwrap` calls with `?` except that the
return types are `Result`. As a result, they must be destructured at the
top level.

## See also:

[`From::from`](../../core/convert/from-trait/from-trait-and-method.md) and [`?`](../../language/statements-and-expressions/expressions/operator-expressions/operator-expressions.md)

Source: [`reenter_question_mark`](https://doc.rust-lang.org/1.100.1/rust-by-example/error/multiple_error_types/reenter_question_mark.html).
