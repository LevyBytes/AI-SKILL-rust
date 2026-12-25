# LoongArch system intrinsics on 32 and 64 bits

- Open when code reads what the processor supports, reads its counter, or changes floating-point or IO control registers. [LoongArch registers: `cpucfg`, `rdtimel_w`, `rdtimeh_w`, `movgr2fcsr`, `movfcsr2gr` and the `iocsrrd` and `iocsrwr` forms](control-registers-and-stable-counter.md).
- Open when memory accesses or newly written instructions must become visible in order, or code traps into a debugger or the kernel. [LoongArch barriers and traps: `dbar`, `ibar`, `brk` and `syscall`](barriers-breakpoint-and-syscall.md).
- Open when a fast scalar estimate of one over a number or over its square root is enough. [LoongArch approximate reciprocals: `frecipe_s`, `frecipe_d`, `frsqrte_s` and `frsqrte_d`](frecipe-and-frsqrte.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
