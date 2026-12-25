# The `naked` attribute

r[attributes.codegen.naked]

r[attributes.codegen.naked.intro]
The *`naked` [attribute](../attributes.md)* prevents the compiler from emitting a function prologue and epilogue for the attributed function --- a *naked function*.

> [!EXAMPLE]
> ```rust
> # #[cfg(target_arch = "x86_64")] {
> /// Adds 3 to the given number.
> // SAFETY: The body respects the "sysv64" calling convention,
> // upholds the signature, and does not fall through.
> #[unsafe(naked)]
> pub extern "sysv64" fn add_n(number: u64) -> u64 {
>     core::arch::naked_asm!(
>         "add rdi, {}",
>         "mov rax, rdi",
>         "ret",
>         const 3,
>     )
> }
> # }
> ```

> [!NOTE]
> The assembly code of a naked function often does not follow the calling convention of any ABI known to the compiler. Such a function should be declared as an [`extern "custom"` function](../../items/functions/extern-custom-functions.md).

r[attributes.codegen.naked.syntax]
The `naked` attribute uses the [MetaWord](../meta-item-attribute-syntax.md) syntax.

r[attributes.codegen.naked.allowed-positions]
The `naked` attribute may only be applied to [free functions](../../items/functions/functions.md), [associated functions](../../items/associated-items/associated-functions-and-methods.md) in an [inherent impl](../../items/implementations/inherent-implementations.md) or [trait impl](../../items/implementations/trait-implementations-and-the-orphan-rule.md), and associated functions in a [trait definition](../../items/traits/traits.md) when those functions have a [default definition](../../items/traits/traits.md).

r[attributes.codegen.naked.duplicates]
Only the first use of `naked` on a function has effect.

> [!NOTE]
> `rustc` lints against any use following the first.

r[attributes.codegen.naked.unsafe]
The `naked` attribute must be marked with [`unsafe`](../attributes.md) because the body must respect the function's calling convention, uphold its signature, and either return or diverge (i.e., not fall through past the end of the assembly code).

r[attributes.codegen.naked.body]
The [function body](../../items/functions/function-parameters-and-body.md) must consist of exactly one [`naked_asm!`](../../inline-assembly/supported-architectures-and-example.md) macro invocation.

r[attributes.codegen.naked.prologue-epilogue]
The compiler emits no prologue or epilogue for a naked function: the assembly code in the [`naked_asm!`](../../inline-assembly/supported-architectures-and-example.md) invocation constitutes its entire body.

r[attributes.codegen.naked.call-stack]
On entry the assembly code may assume that the call stack and register state are valid per the function's signature and calling convention.

r[attributes.codegen.naked.no-duplication]
The compiler may not duplicate the assembly code except when monomorphizing a polymorphic function.

> [!NOTE]
> This guarantee matters for naked functions that define symbols.

r[attributes.codegen.naked.unused-variables]
The [`unused_variables` lint](../../../compiler/lint-list/unused-code/unused-variables-lint.md) is suppressed in naked functions.

r[attributes.codegen.naked.inline]
The [`inline` attribute](the-inline-attribute.md) cannot be applied to a naked function.

r[attributes.codegen.naked.track_caller]
The [`track_caller` attribute](the-track-caller-attribute.md) cannot be applied to a naked function.

r[attributes.codegen.naked.testing]
The [testing attributes](../testing/the-test-attribute.md) cannot be applied to a naked function.

r[attributes.codegen.naked.target_feature]
The [`target_feature` attribute](target-features/the-target-feature-attribute.md) cannot be applied to a naked function.

r[attributes.codegen.naked.abi]
A naked function cannot use the ["Rust" ABI](../../items/external-blocks/standard-abi-strings.md).

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#the-naked-attribute).
