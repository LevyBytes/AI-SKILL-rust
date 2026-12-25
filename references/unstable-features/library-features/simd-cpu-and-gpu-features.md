# Unstable library features: SIMD, CPU feature detection and GPU code

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `gpu_intrinsics` | `intrinsics::gpu`, `intrinsics::gpu::amdgpu_dispatch_ptr` | none |
| `gpu_launch_sized_workgroup_mem` | `intrinsics::gpu::gpu_launch_sized_workgroup_mem` | [#135513](https://github.com/rust-lang/rust/issues/135513) |
| `gpu_offload` | `macros::builtin::offload_kernel`, `offload` | [#131513](https://github.com/rust-lang/rust/issues/131513) |
| `portable_simd` | `Simd::not`, `Simd::cast`, `Simd::Output` and 611 more | [#86656](https://github.com/rust-lang/rust/issues/86656) |
| `stdarch_aarch64_feature_detection` | no public item | [#127764](https://github.com/rust-lang/rust/issues/127764) |
| `stdarch_arm_feature_detection` | no public item | [#111190](https://github.com/rust-lang/rust/issues/111190) |
| `stdarch_internal` | no public item | none |
| `stdarch_loongarch_feature_detection` | no public item | [#117425](https://github.com/rust-lang/rust/issues/117425) |
| `stdarch_mips_feature_detection` | no public item | [#111188](https://github.com/rust-lang/rust/issues/111188) |
| `stdarch_powerpc_feature_detection` | no public item | [#111191](https://github.com/rust-lang/rust/issues/111191) |
| `stdarch_riscv_feature_detection` | no public item | [#111192](https://github.com/rust-lang/rust/issues/111192) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
