# LoongArch32 intrinsics, with the system set that LoongArch64 shares

- Open when 32-bit LoongArch code needs the import path, target `cfg` and nightly feature of its intrinsics. [`core::arch::loongarch32` module](loongarch32-module.md).
- Open when system code must issue the instruction that operates on a cache and its immediate operands matter. [LoongArch32 cache maintenance: `cacop`](cacop-cache-operation.md).
- Open when privileged code reads, writes or exchanges a CSR that an immediate names. [LoongArch32 control and status registers: `csrrd`, `csrwr` and `csrxchg`](csrrd-csrwr-and-csrxchg.md).
- Open when code for either LoongArch width reads counters or the CPU configuration, issues barriers, accesses IO registers or estimates reciprocals. [LoongArch system intrinsics on 32 and 64 bits](loongarch-shared/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
