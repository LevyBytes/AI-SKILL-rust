# MIR calls: `Call`, `TailCall` and `ReturnTo`

## `Call`

```rust
pub fn Call(call: (), goto: ReturnToArg, unwind_action: UnwindActionArg)
```

`std::intrinsics::mir::Call`, also `core::intrinsics::mir::Call`. Nightly-only: `custom_mir`.

Call a function.

The first argument must be of the form `ret_val = fun(arg1, arg2, ...)`.

The second argument must be of the form `ReturnTo(bb)`, where `bb` is the basic block that
will be jumped to after the function returns.

The third argument describes what happens on unwind. It can be one of:

- [`UnwindContinue`](unwind-actions.md#unwindcontinue)
- [`UnwindUnreachable`](unwind-actions.md#unwindunreachable)
- [`UnwindTerminate`](unwind-actions.md#unwindterminate)
- [`UnwindCleanup`](unwind-actions.md#unwindcleanup)

## `ReturnTo`

```rust
pub fn ReturnTo(goto: BasicBlock) -> ReturnToArg
```

`std::intrinsics::mir::ReturnTo`, also `core::intrinsics::mir::ReturnTo`. Nightly-only: `custom_mir`.

## `ReturnToArg` struct

```rust
pub struct ReturnToArg;
```

`std::intrinsics::mir::ReturnToArg`, also `core::intrinsics::mir::ReturnToArg`. Nightly-only: `custom_mir`.

## `TailCall`

```rust
pub fn TailCall<T>(call: T)
```

`std::intrinsics::mir::TailCall`, also `core::intrinsics::mir::TailCall`. Nightly-only: `custom_mir`.

Call a function.

The argument must be of the form `fun(arg1, arg2, ...)`.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L376).
