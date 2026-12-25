# Suppressing the `unused_must_use` lint

> [!NOTE]
> `rustc` lints against use on functions in trait implementations. This may become an error in the future.

r[attributes.diagnostics.must_use.wrapping-suppression]

> [!NOTE]
> Wrapping the result of a `#[must_use]` function in certain expressions can suppress the [fn-based check](must-use-syntax-messages-and-types.md), because the [expression](../../statements-and-expressions/expressions/expressions.md) of the [expression statement](../../statements-and-expressions/statements/expression-statements.md#expression-statements) is not a [call expression](../../statements-and-expressions/expressions/call-expressions.md) or [method call expression](../../statements-and-expressions/expressions/method-call-expressions.md) to a `#[must_use]` function.  The [type-based check](must-use-syntax-messages-and-types.md) still applies if the type of the overall expression is `#[must_use]`.
>
> ```rust
> #![deny(unused_must_use)]
> #[must_use]
> fn f() {}
>
> // The fn-based check does not fire for any of these, because the
> // expression of the expression statement is not a call to a
> // `#[must_use]` function.
> (f(),);                    // Expression is a tuple, not a call.
> Some(f());                 // Callee `Some` is not `#[must_use]`.
> if true { f() } else {};   // Expression is an `if`, not a call.
> match true {               // Expression is a `match`, not a call.
>     _ => f()
> };
> ```
>
> ```rust,compile_fail
> #![deny(unused_must_use)]
> #[must_use]
> struct MustUse;
> fn g() -> MustUse { MustUse }
>
> // Despite the `if` expression not being a call, the type-based check
> // fires because the type of the expression is `MustUse`, which has
> // the `#[must_use]` attribute.
> if true { g() } else { MustUse }; // ERROR: Must be used.
> ```

r[attributes.diagnostics.must_use.underscore-idiom]

> [!NOTE]
> Using a [let statement](../../statements-and-expressions/statements/item-and-let-declaration-statements.md#let-statements) or [destructuring assignment](../../statements-and-expressions/expressions/operator-expressions/destructuring-assignment-syntax-and-desugaring.md) with a pattern of `_` when a must-used value is purposely discarded is idiomatic.
>
> ```rust
> #![deny(unused_must_use)]
> #[must_use]
> fn f() {}
> let _ = f(); // OK.
> _ = f(); // OK.
> ```

Source: [`diagnostics`](https://doc.rust-lang.org/1.100.1/reference/attributes/diagnostics.html#the-must_use-attribute).
