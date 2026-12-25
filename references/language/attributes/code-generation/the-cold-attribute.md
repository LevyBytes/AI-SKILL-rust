# The `cold` attribute

r[attributes.codegen.cold]

r[attributes.codegen.cold.intro]
The *`cold` [attribute](../attributes.md)* suggests that the attributed function is unlikely to be called which may help the compiler produce better code.

> [!EXAMPLE]
> ```rust
> #[cold]
> pub fn example() {}
> ```

r[attributes.codegen.cold.syntax]
The `cold` attribute uses the [MetaWord](../meta-item-attribute-syntax.md) syntax.

r[attributes.codegen.cold.allowed-positions]
The `cold` attribute may only be applied to functions with [bodies](../../items/functions/function-parameters-and-body.md) --- [closures](../../statements-and-expressions/expressions/closure-expressions.md), [async blocks](../../statements-and-expressions/expressions/block-expressions/async-blocks.md), [free functions](../../items/functions/functions.md), [associated functions](../../items/associated-items/associated-functions-and-methods.md) in an [inherent impl](../../items/implementations/inherent-implementations.md) or [trait impl](../../items/implementations/trait-implementations-and-the-orphan-rule.md), and associated functions in a [trait definition](../../items/traits/traits.md) when those functions have a [default definition](../../items/traits/traits.md) .

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

> [!NOTE]
> Though the attribute can be applied to [closures](../../statements-and-expressions/expressions/closure-expressions.md) and [async blocks](../../statements-and-expressions/expressions/block-expressions/async-blocks.md), the usefulness of this is limited as we do not yet support attributes on expressions.

r[attributes.codegen.cold.extern-custom]
The `cold` attribute may not be applied to an [`extern "custom"` function](../../items/functions/extern-custom-functions.md).

```rust,compile_fail
#[cold] // ERROR: Not allowed.
#[unsafe(naked)]
unsafe extern "custom" fn f() {
    core::arch::naked_asm!("ret")
}
```

r[attributes.codegen.cold.duplicates]
Only the first use of `cold` on a function has effect.

> [!NOTE]
> `rustc` lints against any use following the first. This may become an error in the future.

r[attributes.codegen.cold.trait]
When `cold` is applied to a function in a [trait](../../items/traits/traits.md), it applies only to the code of the [default definition](../../items/traits/traits.md).

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#the-cold-attribute).
