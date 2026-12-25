# Code generation attributes: the `inline` attribute

## Code generation attributes

r[attributes.codegen]

r[attributes.codegen.intro]
The following [attributes](../attributes.md) are used for controlling code generation.

## The `inline` attribute

r[attributes.codegen.inline]

r[attributes.codegen.inline.intro]
The *`inline` [attribute](../attributes.md)* suggests whether a copy of the attributed function's code should be placed in the caller rather than generating a call to the function.

> [!EXAMPLE]
> ```rust
> #[inline]
> pub fn example1() {}
>
> #[inline(always)]
> pub fn example2() {}
>
> #[inline(never)]
> pub fn example3() {}
> ```

> [!NOTE]
> `rustc` automatically inlines functions when doing so seems worthwhile. Use this attribute carefully as poor decisions about what to inline can slow down programs.

r[attributes.codegen.inline.syntax]
The syntax for the `inline` attribute is:

```grammar,attributes
@root InlineAttribute ->
      `inline` `(` `always` `)`
    | `inline` `(` `never` `)`
    | `inline`
```

r[attributes.codegen.inline.allowed-positions]
The `inline` attribute may only be applied to functions with [bodies](../../items/functions/function-parameters-and-body.md) --- [closures](../../statements-and-expressions/expressions/closure-expressions.md), [async blocks](../../statements-and-expressions/expressions/block-expressions/async-blocks.md), [free functions](../../items/functions/functions.md), [associated functions](../../items/associated-items/associated-functions-and-methods.md) in an [inherent impl](../../items/implementations/inherent-implementations.md) or [trait impl](../../items/implementations/trait-implementations-and-the-orphan-rule.md), and associated functions in a [trait definition](../../items/traits/traits.md) when those functions have a [default definition](../../items/traits/traits.md) .

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

> [!NOTE]
> [On closures and async blocks the attribute is of limited use](the-cold-attribute.md).
>
> ```rust
> // We allow attributes on statements.
> #[inline] || (); // OK
> #[inline] async {}; // OK
> ```
>
> ```rust,compile_fail,E0658
> // We don't yet allow attributes on expressions.
> let f = #[inline] || (); // ERROR
> ```

r[attributes.codegen.inline.duplicates]
Only the first use of `inline` on a function has effect.

> [!NOTE]
> `rustc` lints against any use following the first. This may become an error in the future.

r[attributes.codegen.inline.modes]
The `inline` attribute supports these modes:

- `#[inline]` *suggests* performing inline expansion.
- `#[inline(always)]` *suggests* that inline expansion should always be performed.
- `#[inline(never)]` *suggests* that inline expansion should never be performed.

> [!NOTE]
> In every form the attribute is a hint. The compiler may ignore it.

r[attributes.codegen.inline.trait]
When `inline` is applied to a function in a [trait](../../items/traits/traits.md), it applies only to the code of the [default definition](../../items/traits/traits.md).

r[attributes.codegen.inline.async]
When `inline` is applied to an [async function](../../items/functions/async-functions.md) or [async closure](../../statements-and-expressions/expressions/async-closures.md), it applies only to the code of the generated `poll` function.

> [!NOTE]
> For more details, see [Rust issue #129347](https://github.com/rust-lang/rust/issues/129347).

r[attributes.codegen.inline.externally-exported]
The `inline` attribute is ignored if the function is externally exported with [`no_mangle`](../../application-binary-interface/the-no-mangle-attribute.md) or [`export_name`](../../application-binary-interface/the-export-name-attribute.md).

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html).
