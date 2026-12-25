# `std::sync::atomic`: Portability

## Portability

All atomic types in this module are guaranteed to be [lock-free](https://en.wikipedia.org/wiki/Non-blocking_algorithm) if they're
available. This means they don't internally acquire a global mutex. Atomic
types and operations are not guaranteed to be wait-free. This means that
operations like `fetch_or` may be implemented with a compare-and-swap loop.

Atomic operations may be implemented at the instruction layer with
larger-size atomics. For example some platforms use 4-byte atomic
instructions to implement `AtomicI8`. Note that this emulation should not
have an impact on correctness of code, it's just something to be aware of.

The atomic types in this module might not be available on all platforms. The
atomic types here are all widely available, however, and can generally be
relied upon existing. Some notable exceptions are:

* PowerPC and MIPS platforms with 32-bit pointers do not have `AtomicU64` or
  `AtomicI64` types.
* Legacy ARM platforms like ARMv4T and ARMv5TE have very limited hardware
  support for atomics. The bare-metal targets disable this module
  entirely, but the Linux targets [use the kernel](https://www.kernel.org/doc/Documentation/arm/kernel_user_helpers.txt) to assist (which comes
  with a performance penalty). It's not until ARMv6K onwards that ARM CPUs
  have support for load/store and Compare and Swap (CAS) atomics in hardware.
* ARMv6-M targets (`thumbv6m-*`) only provide `load` and `store` operations, and do
  not support Compare and Swap (CAS) operations, such as `swap`,
  `fetch_add`, etc. Full CAS support is available on ARMv7-M and ARMv8-M
  (`thumbv7m-*`, `thumbv7em*`, `thumbv8m.base-*` and `thumbv8m.main-*`).

Note that future platforms may be added that also do not have support for
some atomic operations. Maximally portable code will want to be careful
about which atomic types are used. `AtomicUsize` and `AtomicIsize` are
generally the most portable, but even then they're not available everywhere.
For reference, the `std` library requires `AtomicBool`s and pointer-sized atomics, although
`core` does not.

The `#[cfg(target_has_atomic)]` attribute can be used to conditionally
compile based on the target's supported bit widths. It is a key-value
option set for each supported size, with values "8", "16", "32", "64",
"128", and "ptr" for pointer-sized atomics.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
