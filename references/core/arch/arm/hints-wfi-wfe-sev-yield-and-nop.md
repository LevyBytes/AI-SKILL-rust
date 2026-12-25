# Arm hints: `__wfi`, `__wfe`, `__sev`, `__sevl`, `__yield` and `__nop`

Arm hint intrinsics, `std::arch::arm` and `aarch64`. Nightly-only: `stdarch_arm_hints`.

## `__wfi`

```rust
/// Generates a WFI (wait for interrupt) hint instruction, or nothing.
///
/// The WFI instruction allows (but does not require) the processor to enter a
/// low-power state until one of a number of asynchronous events occurs.
pub unsafe fn __wfi();
```

## `__wfe`

```rust
/// Generates a WFE (wait for event) hint instruction, or nothing.
///
/// The WFE instruction allows (but does not require) the processor to enter a
/// low-power state until some event occurs such as a SEV being issued by
/// another processor.
pub unsafe fn __wfe();
```

## `__sev`

```rust
/// Generates a SEV (send a global event) hint instruction.
///
/// This causes an event to be signaled to all processors in a multiprocessor
/// system. It is a NOP on a uniprocessor system.
pub unsafe fn __sev();
```

## `__sevl`

```rust
/// Generates a send a local event hint instruction.
///
/// This causes an event to be signaled to only the processor executing this
/// instruction. In a multiprocessor system, it is not required to affect the
/// other processors.
pub unsafe fn __sevl();
```

## `__yield`

```rust
/// Generates a YIELD hint instruction.
///
/// This enables multithreading software to indicate to the hardware that it is
/// performing a task, for example a spin-lock, that could be swapped out to
/// improve overall system performance.
pub unsafe fn __yield();
```

## `__nop`

```rust
/// Generates an unspecified no-op instruction.
///
/// Note that not all architectures provide a distinguished NOP instruction. On
/// those that do, it is unspecified whether this intrinsic generates it or
/// another instruction. It is not guaranteed that inserting this instruction
/// will increase execution time.
pub unsafe fn __nop();
```

Source: [`hints.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/arm_shared/hints.rs#L20).
