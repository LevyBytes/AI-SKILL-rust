# `core::intrinsics::mir` module: hand-written MIR

- Open when starting with `#[custom_mir]`, or judging whether it is the right tool. [`core::intrinsics::mir` module: purpose and typical usage](mir-module.md).
- Open when a small `#[custom_mir]` function is needed as a pattern, or a mistake in one makes the compiler fail late. [`std::intrinsics::mir`: examples of hand-written MIR](examples.md).
- Open when the exact way to write a MIR construct inside `mir!` is in question. [`std::intrinsics::mir`: syntax of locals, statements, places, operands and terminators](syntax.md).
- Open when a function body needs its locals and basic blocks declared as MIR. [`mir!` macro](mir-macro.md).
- Open when a normal block must be told from a cleanup block, or the return type of a MIR terminator is in question. [`core::intrinsics::mir::BasicBlock` enum](basic-block-enum.md).
- Open when a custom MIR call or drop must say what happens if it panics. [MIR unwind actions: `UnwindContinue`, `UnwindUnreachable`, `UnwindTerminate` and `UnwindCleanup`](unwind-actions.md).
- Open when custom MIR invokes another function and names the block that execution continues in. [MIR calls: `Call`, `TailCall` and `ReturnTo`](calls-with-call-tail-call-and-return-to.md).
- Open when a custom MIR item must state whether a function is safe or unsafe to call. [`std::intrinsics::mir::Safety` enum: `Safe` and `Unsafe`](safety-enum.md).
- Open when custom MIR changes a value's type and must name the kind of conversion. [MIR casts: `CastTransmute`, `CastPtrToPtr`, `CastUnsize`, `Cast`, `CastKind` and `PointerCoercion`](casts-transmute-ptr-to-ptr-and-unsize.md).
- Open when a basic block in custom MIR must end without a call. [MIR terminators: `Return`, `Goto`, `Unreachable`, `Drop` and `UnwindResume`](terminators-return-goto-drop-and-unreachable.md).
- Open when custom MIR marks where a local's memory begins and ends, or states a fact for the optimizer. [MIR statements: `StorageLive`, `StorageDead` and `Assume`](statements-storage-live-storage-dead-and-assume.md).
- Open when custom MIR needs arithmetic with an overflow flag, pointer arithmetic or a wide pointer's extra word. [MIR rvalues: `Checked`, `Offset` and `PtrMetadata`](rvalues-checked-offset-and-ptr-metadata.md).
- Open when custom MIR moves out of a place or refers to a global. [MIR operands: `Move`, `Static` and `StaticMut`](operands-move-static-and-static-mut.md).
- Open when custom MIR reads which variant an enum place holds or changes it. [MIR enum tags: `Discriminant` and `SetDiscriminant`](discriminant-and-set-discriminant.md).
- Open when custom MIR projects into a struct field or an enum variant, or needs an expression treated as a place. [MIR places: `Field`, `Variant` and the `place!` macro](places-field-variant-and-place-macro.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
