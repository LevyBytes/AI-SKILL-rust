# Unstable language features: CPU target features

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | What it allows | Tracking issue |
| --- | --- | --- |
| `aarch64_unstable_target_feature` | The remaining unstable target features on aarch64. | [#150244](https://github.com/rust-lang/rust/issues/150244) |
| `aarch64_ver_target_feature` | Instruction set "version" target features on aarch64. | [#150245](https://github.com/rust-lang/rust/issues/150245) |
| `apx_target_feature` | The `apxf` target feature on x86 | [#139284](https://github.com/rust-lang/rust/issues/139284) |
| `arm_target_feature` | Target features on arm. | [#150246](https://github.com/rust-lang/rust/issues/150246) |
| `avr_target_feature` | Target features on avr. | [#146889](https://github.com/rust-lang/rust/issues/146889) |
| `avx10_target_feature` | Allows using Intel AVX10 target features and intrinsics | [#138843](https://github.com/rust-lang/rust/issues/138843) |
| `bpf_target_feature` | Target features on bpf. | [#150247](https://github.com/rust-lang/rust/issues/150247) |
| `clflushopt_target_feature` | The `clflushopt` target feature on x86. | [#157096](https://github.com/rust-lang/rust/issues/157096) |
| `csky_target_feature` | Target features on csky. | [#150248](https://github.com/rust-lang/rust/issues/150248) |
| `effective_target_features` | Allows features to allow target\_feature to better interact with traits. | [#143352](https://github.com/rust-lang/rust/issues/143352) |
| `ermsb_target_feature` | ermsb target feature on x86. | [#150249](https://github.com/rust-lang/rust/issues/150249) |
| `fma4_target_feature` | fma4 target feature on x86. | [#155233](https://github.com/rust-lang/rust/issues/155233) |
| `hexagon_target_feature` | Target features on hexagon. | [#150250](https://github.com/rust-lang/rust/issues/150250) |
| `lahfsahf_target_feature` | lahfsahf target feature on x86. | [#150251](https://github.com/rust-lang/rust/issues/150251) |
| `loongarch_target_feature` | Target features on loongarch. | [#150252](https://github.com/rust-lang/rust/issues/150252) |
| `m68k_target_feature` | Target features on m68k. | [#134328](https://github.com/rust-lang/rust/issues/134328) |
| `mips_target_feature` | Target features on mips. | [#150253](https://github.com/rust-lang/rust/issues/150253) |
| `movrs_target_feature` | The `movrs` target feature on x86. | [#137976](https://github.com/rust-lang/rust/issues/137976) |
| `naked_functions_target_feature` | Allows using `#[target_feature(enable = "...")]` on `#[naked]` on functions. | [#138568](https://github.com/rust-lang/rust/issues/138568) |
| `nvptx_target_feature` | Target features on nvptx. | [#150254](https://github.com/rust-lang/rust/issues/150254) |
| `powerpc_target_feature` | Target features on powerpc. | [#150255](https://github.com/rust-lang/rust/issues/150255) |
| `prfchw_target_feature` | The prfchw target feature on x86. | [#150256](https://github.com/rust-lang/rust/issues/150256) |
| `riscv_target_feature` | Target features on riscv. | [#150257](https://github.com/rust-lang/rust/issues/150257) |
| `rtm_target_feature` | The rtm target feature on x86. | [#150258](https://github.com/rust-lang/rust/issues/150258) |
| `s390x_target_feature` | Target features on s390x. | [#150259](https://github.com/rust-lang/rust/issues/150259) |
| `sparc_target_feature` | Target features on sparc. | [#132783](https://github.com/rust-lang/rust/issues/132783) |
| `wasm_target_feature` | Target features on wasm. | [#150260](https://github.com/rust-lang/rust/issues/150260) |
| `x86_amx_intrinsics` | Allows use of x86 `AMX` target-feature attributes and intrinsics | [#126622](https://github.com/rust-lang/rust/issues/126622) |
| `x87_target_feature` | The x87 target feature on x86. | [#150261](https://github.com/rust-lang/rust/issues/150261) |
| `xop_target_feature` | Allows use of the `xop` target-feature | [#127208](https://github.com/rust-lang/rust/issues/127208) |
| `xtensa_target_feature` | Allows use of the Xtensa target-features | [#157063](https://github.com/rust-lang/rust/issues/157063) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/language-features.html), generated from source.
