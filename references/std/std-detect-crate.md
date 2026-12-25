# `std_detect` crate

Run-time feature detection for the Rust standard library.

To detect whether a feature is enabled in the system running the binary
use one of the appropriate macro for the target:

* `x86` and `x86_64`: [`is_x86_feature_detected`](cpu-feature-detection-macros/is-x86-feature-detected-macro.md)
* `arm`: [`is_arm_feature_detected`](cpu-feature-detection-macros/is-arm-feature-detected-macro.md)
* `aarch64`: [`is_aarch64_feature_detected`](cpu-feature-detection-macros/is-aarch64-feature-detected-macro.md)
* `riscv`: [`is_riscv_feature_detected`](cpu-feature-detection-macros/is-riscv-feature-detected-macro.md)
* `mips`: [`is_mips_feature_detected`](cpu-feature-detection-macros/is-mips-and-is-mips64-feature-detected.md#is_mips_feature_detected)
* `mips64`: [`is_mips64_feature_detected`](cpu-feature-detection-macros/is-mips-and-is-mips64-feature-detected.md#is_mips64_feature_detected)
* `powerpc`: [`is_powerpc_feature_detected`](cpu-feature-detection-macros/is-powerpc-and-is-powerpc64-feature-detected.md#is_powerpc_feature_detected)
* `powerpc64`: [`is_powerpc64_feature_detected`](cpu-feature-detection-macros/is-powerpc-and-is-powerpc64-feature-detected.md#is_powerpc64_feature_detected)
* `loongarch`: [`is_loongarch_feature_detected`](cpu-feature-detection-macros/is-loongarch-feature-detected-macro.md)
* `s390x`: [`is_s390x_feature_detected`](cpu-feature-detection-macros/is-s390x-feature-detected-macro.md)

Source: [`std_detect`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/lib.rs).
