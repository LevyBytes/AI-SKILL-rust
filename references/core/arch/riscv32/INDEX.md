# RISC-V intrinsics for RV32, with the set that RV64 shares

- Open when kernel, hypervisor or spin-loop code on RV32 or RV64 waits, fences, invalidates address translations or accesses guest memory. [RISC-V privileged, hint and hypervisor intrinsics](riscv-shared/INDEX.md).
- Open when RISC-V code processes 8-bit or 16-bit integers packed in a general register. [RISC-V packed SIMD intrinsics](riscv-shared-p/INDEX.md).
- Open when RISC-V code multiplies without carries, combines the bits of each byte, looks up bytes or nibbles in a register or interleaves bits. [RISC-V bit manipulation intrinsics](riscv-shared-zb/INDEX.md).
- Open when RV32 or RV64 code speeds up SHA-224, SHA-256, SM3 or SM4 with constant-time instructions. [RISC-V scalar SHA-256, SM3 and SM4 intrinsics](riscv-shared-zk/INDEX.md).
- Open when 32-bit RISC-V code speeds up AES or SHA-512 with constant-time instructions. [RV32 scalar AES and SHA-512 intrinsics](zk/INDEX.md).
- Open when 32-bit RISC-V code needs the import path, target `cfg` and nightly feature of its intrinsics. [`core::arch::riscv32` module](riscv32-module.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
