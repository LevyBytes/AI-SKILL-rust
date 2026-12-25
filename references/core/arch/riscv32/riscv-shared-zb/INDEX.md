# RISC-V bit manipulation intrinsics

- Open when each byte must become all ones if any of its bits is set and stay zero otherwise. [RISC-V OR-combine within bytes: `orc_b`](orc-b-or-combine-bytes.md).
- Open when the low, high or reversed part of a product without carries is needed. [RISC-V carry-less multiply: `clmul`, `clmulh` and `clmulr`](clmul-clmulh-and-clmulr.md).
- Open when bytes or nibbles in one register select entries of a table held in another. [RISC-V lookup inside a register: `xperm8` and `xperm4`](xperm8-and-xperm4.md).
- Open when the two halves of a 32-bit word must alternate bit by bit, or be separated again. [RV32 bit interleaving: `zip` and `unzip`](zip-and-unzip.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
