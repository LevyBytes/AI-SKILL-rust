# Drop elaboration and const-eval

## Aside: drop elaboration and const-eval

In Rust, functions that are eligible for evaluation at compile-time must be
marked explicitly using the `const` keyword.
This includes implementations  of the `Drop` trait, which may or may not be `const`.
Code that is eligible for compile-time evaluation may only call `const` functions, so any calls to
non-const `Drop` implementations in such code must be forbidden.

A call to a `Drop` impl is encoded as a `Drop` terminator in the MIR.
However,
as we discussed above, a `Drop` terminator in newly built MIR does not
necessarily result in a call to `Drop::drop`.
The drop target may be uninitialized at that point.
This means that checking for non-const `Drop`s on the newly built MIR can result in spurious errors.
Instead, we wait until after
drop elaboration runs, which eliminates `Dead` drops (ones where the target is
known to be uninitialized) to run these checks.

Source: [`drop-elaboration`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/mir/drop-elaboration.md#aside-drop-elaboration-and-const-eval).
