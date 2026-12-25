# MIR unwind actions: `UnwindContinue`, `UnwindUnreachable`, `UnwindTerminate` and `UnwindCleanup`

## `UnwindContinue`

```rust
pub fn UnwindContinue() -> UnwindActionArg
```

`std::intrinsics::mir::UnwindContinue`, also `core::intrinsics::mir::UnwindContinue`. Nightly-only: `custom_mir`.

An unwind action that continues unwinding.

## `UnwindUnreachable`

```rust
pub fn UnwindUnreachable() -> UnwindActionArg
```

`std::intrinsics::mir::UnwindUnreachable`, also `core::intrinsics::mir::UnwindUnreachable`. Nightly-only: `custom_mir`.

An unwind action that triggers undefined behavior.

## `UnwindTerminate`

```rust
pub fn UnwindTerminate(reason: UnwindTerminateReason) -> UnwindActionArg
```

`std::intrinsics::mir::UnwindTerminate`, also `core::intrinsics::mir::UnwindTerminate`. Nightly-only: `custom_mir`.

An unwind action that terminates the execution.

`UnwindTerminate` can also be used as a terminator.

## `UnwindCleanup`

```rust
pub fn UnwindCleanup(goto: BasicBlock) -> UnwindActionArg
```

`std::intrinsics::mir::UnwindCleanup`, also `core::intrinsics::mir::UnwindCleanup`. Nightly-only: `custom_mir`.

An unwind action that continues execution in a given basic block.

## `UnwindTerminateReason` enum

```rust
pub enum UnwindTerminateReason {
    Abi,
    InCleanup,
}
```

`std::intrinsics::mir::UnwindTerminateReason`, also `core::intrinsics::mir::UnwindTerminateReason`. Nightly-only: `custom_mir`.

The reason we are terminating the process during unwinding.

### Variants

- **`Abi`**: Unwinding is just not possible given the ABI of this function.
- **`InCleanup`**: We were already cleaning up for an ongoing unwind, and a *second*, *nested* unwind was
  triggered by the drop glue.

## `UnwindActionArg` struct

```rust
pub struct UnwindActionArg;
```

`std::intrinsics::mir::UnwindActionArg`, also `core::intrinsics::mir::UnwindActionArg`. Nightly-only: `custom_mir`.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L330).
