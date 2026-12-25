# The `instruction_set` attribute: ARM and Thumb code

r[attributes.codegen.instruction_set]

r[attributes.codegen.instruction_set.intro]
The *`instruction_set` [attribute](../attributes.md)* specifies the instruction set that a function will use during code generation. This allows mixing more than one instruction set in a single program.

> [!EXAMPLE]
> 
> ```rust,ignore
> #[instruction_set(arm::a32)]
> fn arm_code() {}
>
> #[instruction_set(arm::t32)]
> fn thumb_code() {}
> ```

r[attributes.codegen.instruction_set.syntax]
The `instruction_set` attribute uses the [MetaListPaths](../meta-item-attribute-syntax.md) syntax to specify a single path consisting of the architecture family name and instruction set name.

r[attributes.codegen.instruction_set.allowed-positions]
The `instruction_set` attribute may only be applied to functions with [bodies](../../items/functions/function-parameters-and-body.md) --- [closures](../../statements-and-expressions/expressions/closure-expressions.md), [async blocks](../../statements-and-expressions/expressions/block-expressions/async-blocks.md), [free functions](../../items/functions/functions.md), [associated functions](../../items/associated-items/associated-functions-and-methods.md) in an [inherent impl](../../items/implementations/inherent-implementations.md) or [trait impl](../../items/implementations/trait-implementations-and-the-orphan-rule.md), and associated functions in a [trait definition](../../items/traits/traits.md) when those functions have a [default definition](../../items/traits/traits.md) .

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

> [!NOTE]
> [On closures and async blocks the attribute is of limited use](the-cold-attribute.md).

r[attributes.codegen.instruction_set.duplicates]
The `instruction_set` attribute may be used only once on a function.

r[attributes.codegen.instruction_set.target-limits]
The `instruction_set` attribute may only be used with a target that supports the given value.

r[attributes.codegen.instruction_set.inline-asm]
When the `instruction_set` attribute is used, any inline assembly in the function must use the specified instruction set instead of the target default.

## `instruction_set` on ARM

r[attributes.codegen.instruction_set.arm]

When targeting the `ARMv4T` and `ARMv5te` architectures, the supported values for `instruction_set` are:

- `arm::a32` --- Generate the function as A32 "ARM" code.
- `arm::t32` --- Generate the function as T32 "Thumb" code.

If the address of the function is taken as a function pointer, the low bit of the address will depend on the selected instruction set:

- For `arm::a32` ("ARM"), it will be 0.
- For `arm::t32` ("Thumb"), it will be 1.

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#the-instruction_set-attribute).
