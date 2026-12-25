# Additional information: detecting enabled features at compile time and run time

r[attributes.codegen.target_feature.info]

r[attributes.codegen.target_feature.remark-cfg]
See the [`target_feature` conditional compilation option](../../../conditional-compilation/target-feature.md) for selectively
enabling or disabling compilation of code based on compile-time settings. Note
that this option is not affected by the `target_feature` attribute, and is
only driven by the features enabled for the entire crate.

r[attributes.codegen.target_feature.remark-rt]
Whether a feature is enabled can be checked at runtime using a platform-specific macro from the standard library, for instance [`is_x86_feature_detected`](../../../../std/cpu-feature-detection-macros/is-x86-feature-detected-macro.md) or [`is_aarch64_feature_detected`](../../../../std/cpu-feature-detection-macros/is-aarch64-feature-detected-macro.md).

> [!NOTE]
> `rustc` has a default set of features enabled for each target and CPU. The CPU may be chosen with the [`-C target-cpu`](../../../../compiler/command-line-arguments/codegen-options/target-cpu-tune-cpu-and-target-feature.md#target-cpu) flag. Individual features may be enabled or disabled for an entire crate with the [`-C target-feature`](../../../../compiler/command-line-arguments/codegen-options/target-cpu-tune-cpu-and-target-feature.md#target-feature) flag.

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#additional-information).
