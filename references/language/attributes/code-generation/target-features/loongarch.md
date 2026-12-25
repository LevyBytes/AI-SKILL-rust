# Available features on `loongarch`

r[attributes.codegen.target_feature.loongarch]

On this platform the use of `#[target_feature]` functions follows the
[above restrictions](the-target-feature-attribute.md).

Feature     | Implicitly Enables  | Description
------------|---------------------|-------------------
`f`         |                     | [F](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-fp_sp) --- Single-precision float-point instructions
`d`         | `f`                 | [D](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-fp_dp) --- Double-precision float-point instructions
`frecipe`   |                     | [FRECIPE](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-frecipe) --- Reciprocal approximation instructions
`lasx`      | `lsx`               | [LASX](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-lasx) --- 256-bit vector instructions
`lbt`       |                     | [LBT](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-lbt_x86) --- Binary translation instructions
`lsx`       | `d`                 | [LSX](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-lsx) --- 128-bit vector instructions
`lvz`       |                     | [LVZ](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-lvz) --- Virtualization instructions
`div32`     |                     | [DIV32](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-div32) --- Division instructions accepting non-sign-extended 32-bit operands
`lam-bh`    |                     | [LAM-BH](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-lam_bh) --- Atomic swap and add instructions for byte and halfword
`lamcas`    |                     | [LAMCAS](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-lamcas) --- Atomic compare-and-swap instructions for byte, halfword, word, and doubleword
`ld-seq-sa` |                     | [LD-SEQ-SA](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-ld_seq_sa) --- Sequential ordering of load operations to the same address
`scq`       |                     | [SCQ](https://loongson.github.io/LoongArch-Documentation/LoongArch-Vol1-EN.html#cpucfg-scq) --- Store-conditional quadword instructions

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#loongarch).
