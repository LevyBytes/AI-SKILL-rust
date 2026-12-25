# `is_x86_feature_detected!`: how detection works

`std::arch::is_x86_feature_detected`. Stable since 1.27.0. Available with `cfg(any(target_arch = "x86", target_arch = "x86_64"))`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

Runtime detection currently relies mostly on the `cpuid` instruction.

This macro only takes one argument which is a string literal of the feature
being tested for. The feature names supported are the lowercase versions of
the ones defined by Intel in [their documentation](https://software.intel.com/sites/landingpage/IntrinsicsGuide).

Source: [`x86.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/x86.rs#L18).
