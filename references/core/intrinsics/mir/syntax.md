# `std::intrinsics::mir`: syntax of locals, statements, places, operands and terminators

## Syntax

The lists below are an exhaustive description of how various MIR constructs can be created.
Anything missing from the list should be assumed to not be supported, PRs welcome.

##### Locals

 - The `_0` return local can always be accessed via `RET`.
 - Arguments can be accessed via their regular name.
 - All other locals need to be declared with `let` somewhere and then can be accessed by name.

##### Places

 - Locals implicitly convert to places.
 - Field accesses, derefs, and indexing work normally.
 - Fields in variants can be accessed via the [`Variant`](places-field-variant-and-place-macro.md#variant) and [`Field`](places-field-variant-and-place-macro.md#field) associated functions,
   see their documentation for details.

##### Operands

 - Places implicitly convert to `Copy` operands.
 - `Move` operands can be created via [`Move`](operands-move-static-and-static-mut.md#move).
 - Const blocks, literals, named constants, and const params all just work.
 - [`Static`](operands-move-static-and-static-mut.md#static) and [`StaticMut`](operands-move-static-and-static-mut.md#staticmut) can be used to create `&T` and `*mut T`s to statics. These are
   constants in MIR and the only way to access statics.

##### Statements

 - Assign statements work via normal Rust assignment.
 - [`StorageLive`](statements-storage-live-storage-dead-and-assume.md#storagelive), [`StorageDead`](statements-storage-live-storage-dead-and-assume.md#storagedead) statements have an associated function.

##### Rvalues

 - Operands implicitly convert to `Use` rvalues.
 - `&`, `&mut`, `addr_of!`, and `addr_of_mut!` all work to create their associated rvalue.
 - [`CastTransmute`](casts-transmute-ptr-to-ptr-and-unsize.md#casttransmute), [`CastPtrToPtr`](casts-transmute-ptr-to-ptr-and-unsize.md#castptrtoptr), [`CastUnsize`](casts-transmute-ptr-to-ptr-and-unsize.md#castunsize), and [`Discriminant`](discriminant-and-set-discriminant.md#discriminant)
   have associated functions.
 - Unary and binary operations use their normal Rust syntax - `a * b`, `!c`, etc.
 - The binary operation `Offset` can be created via [`Offset`](rvalues-checked-offset-and-ptr-metadata.md#offset).
 - Checked binary operations are represented by wrapping the associated binop in [`Checked`](rvalues-checked-offset-and-ptr-metadata.md#checked).
 - Array repetition syntax (`[foo; 10]`) creates the associated rvalue.

##### Terminators

 - [`Goto`](terminators-return-goto-drop-and-unreachable.md#goto), [`Return`](terminators-return-goto-drop-and-unreachable.md#return), [`Unreachable`](terminators-return-goto-drop-and-unreachable.md#unreachable) and [`Drop`](terminators-return-goto-drop-and-unreachable.md#drop) have associated functions.
 - `match some_int_operand` becomes a `SwitchInt`. Each arm should be `literal => basic_block`
    - The exception is the last arm, which must be `_ => basic_block` and corresponds to the
      otherwise branch.
 - [`Call`](calls-with-call-tail-call-and-return-to.md#call) has an associated function as well, with special syntax:
   `Call(ret_val = function(arg1, arg2, ...), ReturnTo(next_block), UnwindContinue())`.
 - [`TailCall`](calls-with-call-tail-call-and-return-to.md#tailcall) does not have a return destination or next block, so its syntax is just
   `TailCall(function(arg1, arg2, ...))`.

##### Debuginfo

Debuginfo associates source code variable names (of variables that may not exist any more) with
MIR expressions that indicate where the value of that variable is stored. The syntax to do so
is:

```text
debug source_var_name => expression;
```

Both places and constants are supported in the `expression`.

```rust
#![allow(internal_features)]
#![feature(core_intrinsics, custom_mir)]

use core::intrinsics::mir::*;

#[custom_mir(dialect = "built")]
fn debuginfo(arg: Option<&i32>) {
    mir!(
        // Debuginfo for a source variable `plain_local` that just duplicates `arg`.
        debug plain_local => arg;
        // Debuginfo for a source variable `projection` that can be computed by dereferencing
        // a field of `arg`.
        debug projection => *Field::<&i32>(Variant(arg, 1), 0);
        // Debuginfo for a source variable `constant` that always holds the value `5`.
        debug constant => 5_usize;
        {
            Return()
        }
    )
}
```

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs).
