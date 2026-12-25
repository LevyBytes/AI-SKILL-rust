# Extern "custom" functions

r[items.fn.extern.custom]

r[items.fn.extern.custom.intro]
An `extern "custom"` function has an unknown, custom ABI. The only way to call such a function is via [inline assembly](../../inline-assembly/supported-architectures-and-example.md).

> [!EXAMPLE]
> ```rust
> # #[cfg(target_arch = "x86_64")] {
> # use core::arch::{asm, naked_asm};
> #
> /// Adds 1 to `rax`.
> ///
> /// This function uses a custom calling convention: the argument is
> /// passed in `rax`, the result is returned in `rax`, the flags may
> /// be clobbered, and all other registers are preserved.
> #[unsafe(naked)]
> unsafe extern "custom" fn increment() {
>     naked_asm!(
>         "add rax, 1",
>         "ret",
>     )
> }
>
> let mut x: u64 = 41;
> // SAFETY: The inline assembly respects the calling convention of
> // `increment`: the argument is passed in `rax`, the result is read
> // from `rax`, and no other registers are affected.
> unsafe {
>     asm!(
>         "call {}",
>         sym increment,
>         inout("rax") x,
>     );
> }
> assert_eq!(x, 42);
> # }
> ```

r[items.fn.extern.custom.signature]
An `extern "custom"` function must:

- Be `unsafe`.
- Not have any parameters.
- Return the [unit type](../../type-system/types/tuple-types.md), with the return type either omitted or written explicitly as `()`.

> [!NOTE]
> The rule is syntactic. The return type may not be a type alias, even one defined to be the [unit type](../../type-system/types/tuple-types.md).
>
> ```rust,compile_fail
> type Unit = ();
>
> #[unsafe(naked)]
> unsafe extern "custom" fn f() -> Unit { // ERROR: Not explicit `()`.
>     core::arch::naked_asm!("ret")
> }
> ```

r[items.fn.extern.custom.naked]
An `extern "custom"` function definition must be a [naked function](../../attributes/code-generation/the-naked-attribute.md#the-naked-attribute).

Source: [`functions`](https://doc.rust-lang.org/1.100.1/reference/items/functions.html#extern-custom).
