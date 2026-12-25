# Available features on `riscv32` or `riscv64`

r[attributes.codegen.target_feature.riscv]

On this platform the use of `#[target_feature]` functions follows the
[above restrictions](the-target-feature-attribute.md).

Further documentation on these features can be found in their respective
specification. Many specifications are described in the [RISC-V ISA Manual](https://github.com/riscv/riscv-isa-manual),
[version 20250508](https://github.com/riscv/riscv-isa-manual/tree/20250508), or in another manual hosted on the [RISC-V GitHub Account](https://github.com/riscv).

Feature     | Implicitly Enables  | Description
------------|---------------------|-------------------
`a`         | `zaamo`, `zalrsc`   | [A](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/a-st-ext.adoc) --- Atomic instructions
`b`         | `zba`, `zbc`, `zbs` | [B](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Bit Manipulation instructions
`c`         | `zca`               | [C](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/c-st-ext.adoc) --- Compressed instructions
`m`         |                     | [M](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/m-st-ext.adoc) --- Integer Multiplication and Division instructions
`za64rs`    | `za128rs`           | [Za64rs](https://github.com/riscv/riscv-profiles/blob/rva23-rvb23-ratified/src/rva23-profile.adoc) --- Platform Behavior: Naturally aligned Reservation sets with ≦ 64 Bytes
`za128rs`   |                     | [Za128rs](https://github.com/riscv/riscv-profiles/blob/v1.0/profiles.adoc) --- Platform Behavior: Naturally aligned Reservation sets with ≦ 128 Bytes
`zaamo`     |                     | [Zaamo](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/a-st-ext.adoc) --- Atomic Memory Operation instructions
`zabha`     | `zaamo`             | [Zabha](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zabha.adoc) --- Byte and Halfword Atomic Memory Operation instructions
`zacas`     | `zaamo`             | [Zacas](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zacas.adoc) --- Atomic Compare-and-Swap (CAS) instructions
`zalrsc`    |                     | [Zalrsc](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/a-st-ext.adoc) --- Load-Reserved/Store-Conditional instructions
`zama16b`   |                     | [Zama16b](https://github.com/riscv/riscv-profiles/blob/rva23-rvb23-ratified/src/rva23-profile.adoc) --- Platform Behavior: Misaligned loads, stores, and AMOs to main memory regions that do not cross a naturally aligned 16-byte boundary are atomic
`zawrs`     |                     | [Zawrs](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zawrs.adoc) --- Wait-on-Reservation-Set instructions
`zba`       |                     | [Zba](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Address Generation instructions
`zbb`       |                     | [Zbb](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Basic bit-manipulation
`zbc`       | `zbkc`              | [Zbc](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Carry-less multiplication
`zbkb`      |                     | [Zbkb](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Bit Manipulation Instructions for Cryptography
`zbkc`      |                     | [Zbkc](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Carry-less multiplication for Cryptography
`zbkx`      |                     | [Zbkx](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Crossbar permutations
`zbs`       |                     | [Zbs](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/b-st-ext.adoc) --- Single-bit instructions
`zca`       |                     | [Zca](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zc.adoc) --- Compressed instructions: integer part subset
`zcb`       | `zca`               | [Zcb](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zc.adoc) --- Simple Code-size Saving Compressed instructions
`zcmop`     | `zca`               | [Zcmop](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zimop.adoc) --- Compressed May-Be-Operations
`zic64b`    |                     | [Zic64b](https://github.com/riscv/riscv-profiles/blob/v1.0/profiles.adoc) --- Platform Behavior: Naturally aligned 64 byte Cache blocks
`zicbom`    |                     | [Zicbom](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/cmo.adoc) --- Cache-Block Management instructions
`zicbop`    |                     | [Zicbop](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/cmo.adoc) --- Cache-Block Prefetch Hint instructions
`zicboz`    |                     | [Zicboz](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/cmo.adoc) --- Cache-Block Zero instruction
`ziccamoa`  |                     | [Ziccamoa](https://github.com/riscv/riscv-profiles/blob/v1.0/profiles.adoc) --- Platform Behavior: Cacheable and Coherent Main memory supports all basic atomic operations
`ziccif`    |                     | [Ziccif](https://github.com/riscv/riscv-profiles/blob/v1.0/profiles.adoc) --- Platform Behavior: Cacheable and Coherent Main memory supports instruction fetch and fetches of naturally aligned power-of-2 sizes up to `min(ILEN,XLEN)` are atomic
`zicclsm`   |                     | [Zicclsm](https://github.com/riscv/riscv-profiles/blob/v1.0/profiles.adoc) --- Platform Behavior: Cacheable and Coherent Main memory supports misaligned load/store accesses
`ziccrse`   |                     | [Ziccrse](https://github.com/riscv/riscv-profiles/blob/v1.0/profiles.adoc) --- Platform Behavior: Cacheable and Coherent Main memory guarantees eventual success on LR/SC sequences
`zicntr`    | `zicsr`             | [Zicntr](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/counters.adoc) --- Base Counters and Timers
`zicond`    |                     | [Zicond](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zicond.adoc) --- Integer Conditional Operation instructions
`zicsr`     |                     | [Zicsr](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zicsr.adoc) --- Control and Status Register (CSR) instructions
`zifencei`  |                     | [Zifencei](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zifencei.adoc) --- Instruction-Fetch Fence instruction
`zihintntl`   |                   | [Zihintntl](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zihintntl.adoc) --- Non-Temporal Locality Hint instructions
`zihintpause` |                   | [Zihintpause](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zihintpause.adoc) --- Pause Hint instruction
`zihpm`     | `zicsr`             | [Zihpm](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/counters.adoc) --- Hardware Performance Counters
`zimop`     |                     | [Zimop](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/zimop.adoc) --- May-Be-Operations
`zk`        | `zkn`, `zkr`, `zks`, `zkt`, `zbkb`, `zbkc`, `zkbx` | [Zk](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- Scalar Cryptography
`zkn`       | `zknd`, `zkne`, `zknh`, `zbkb`, `zbkc`, `zkbx`     | [Zkn](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- NIST Algorithm suite extension
`zknd`      |                                                    | [Zknd](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- NIST Suite: AES Decryption
`zkne`      |                                                    | [Zkne](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- NIST Suite: AES Encryption
`zknh`      |                                                    | [Zknh](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- NIST Suite: Hash Function Instructions
`zkr`       |                                                    | [Zkr](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- Entropy Source Extension
`zks`       | `zksed`, `zksh`, `zbkb`, `zbkc`, `zkbx`            | [Zks](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- ShangMi Algorithm Suite
`zksed`     |                                                    | [Zksed](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- ShangMi Suite: SM4 Block Cipher Instructions
`zksh`      |                                                    | [Zksh](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- ShangMi Suite: SM3 Hash Function Instructions
`zkt`       |                                                    | [Zkt](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/scalar-crypto.adoc) --- Data Independent Execution Latency Subset
`ztso`      |                     | [Ztso](https://github.com/riscv/riscv-isa-manual/blob/20250508/src/ztso-st-ext.adoc) --- Total Store Ordering

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#riscv32-or-riscv64).
