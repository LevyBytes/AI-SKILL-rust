# `asm_unwind` language feature

The tracking issue for this feature is: [#93334](https://github.com/rust-lang/rust/issues/93334)

------------------------

This feature adds a `may_unwind` option to `asm!` which allows an `asm` block to unwind stack and be part of the stack unwinding process. This option is only supported by the LLVM backend right now.

Source: [`asm-unwind`](https://doc.rust-lang.org/1.100.1/unstable-book/language-features/asm-unwind.html).
