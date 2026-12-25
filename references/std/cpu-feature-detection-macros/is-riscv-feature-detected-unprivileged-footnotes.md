# `is_riscv_feature_detected!`: footnotes and draft instruction sets

[^ima]: Or enabled when the IMA base behavior is detected on the Linux
kernel version 6.4 or later (for bases, the only matching one -- either
`"rv32i"` or `"rv64i"` -- is enabled).

[^cntr]: Even if this extension is available, it does not necessarily
mean all performance counters are accessible.
For example, accesses to all performance counters except `time`
(wall-clock) are blocked by default on the Linux kernel
version 6.6 or later.
Also beware that, even if performance counters like `cycle` and
`instret` are accessible, their value can be unreliable (e.g. returning
the constant value) under certain circumstances.

[^dep]: Or enabled as a dependency of another extension (a superset)
even if runtime detection of this feature itself is not supported (as
long as the runtime detection of the superset is supported).

[^zkr]: Linux does not report existence of this extension even if
supported by the hardware mainly because the `seed` CSR on the Zkr
extension (which provides hardware-based randomness) is normally
inaccessible from the user mode.
For the Zk extension features except this CSR, check existence of both
`"zkn"` and `"zkt"` features instead.

There's also bases and extensions marked as standard instruction set,
but they are in frozen or draft state. These instruction sets are also
reserved by this macro and can be detected in the future platforms.

Draft RISC-V instruction sets:

* RV128I: `"rv128i"`
* J: `"j"`
* P: `"p"`
* Zam: `"zam"`

Source: [`riscv.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/riscv.rs#L3).
