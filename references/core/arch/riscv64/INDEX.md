# RISC-V intrinsics that only RV64 has

- Open when 64-bit RISC-V code needs the import path, target `cfg` and nightly feature of its intrinsics. [`core::arch::riscv64` module](riscv64-module.md).
- Open when a hypervisor on a 64-bit hart reads an unsigned word or a doubleword as its virtual machine would. [RV64 loads from guest memory: `hlv_wu` and `hlv_d`](hlv-wu-and-hlv-d.md).
- Open when a hypervisor on a 64-bit hart writes a doubleword as its virtual machine would. [RV64 store to guest memory: `hsv_d`](hsv-d-store-guest-doubleword.md).
- Open when 64-bit RISC-V code speeds up AES or SHA-512 with constant-time instructions. [RV64 scalar AES and SHA-512 intrinsics](zk/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
