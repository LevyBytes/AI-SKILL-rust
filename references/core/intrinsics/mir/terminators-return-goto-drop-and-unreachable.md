# MIR terminators: `Return`, `Goto`, `Unreachable`, `Drop` and `UnwindResume`

## `Return`

```rust
pub fn Return() -> BasicBlock
```

`std::intrinsics::mir::Return`, also `core::intrinsics::mir::Return`. Nightly-only: `custom_mir`.

## `Goto`

```rust
pub fn Goto(destination: BasicBlock) -> BasicBlock
```

`std::intrinsics::mir::Goto`, also `core::intrinsics::mir::Goto`. Nightly-only: `custom_mir`.

## `Unreachable`

```rust
pub fn Unreachable() -> BasicBlock
```

`std::intrinsics::mir::Unreachable`, also `core::intrinsics::mir::Unreachable`. Nightly-only: `custom_mir`.

## `Drop`

```rust
pub fn Drop<T>(place: T, goto: ReturnToArg, unwind_action: UnwindActionArg)
```

`std::intrinsics::mir::Drop`, also `core::intrinsics::mir::Drop`. Nightly-only: `custom_mir`.

Drop the contents of a place.

The first argument must be a place.

The second argument must be of the form `ReturnTo(bb)`, where `bb` is the basic block that
will be jumped to after the destructor returns.

The third argument describes what happens on unwind. It can be one of:

- [`UnwindContinue`](unwind-actions.md#unwindcontinue)
- [`UnwindUnreachable`](unwind-actions.md#unwindunreachable)
- [`UnwindTerminate`](unwind-actions.md#unwindterminate)
- [`UnwindCleanup`](unwind-actions.md#unwindcleanup)

## `UnwindResume`

```rust
pub fn UnwindResume()
```

`std::intrinsics::mir::UnwindResume`, also `core::intrinsics::mir::UnwindResume`. Nightly-only: `custom_mir`.

A terminator that resumes the unwinding.

Source: [`mir.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mir.rs#L358).
