# `is_riscv_feature_detected!`: platform differences and implied features

## Platform-specific/agnostic Behavior and Availability

Runtime detection depends on the platform-specific feature detection
facility and its availability per feature is
highly platform/version-specific.

Still, a best-effort attempt is performed to enable subset/dependent
features if a superset feature is enabled regardless of the platform.
For instance, if the A extension (`"a"`) is enabled, its subsets (the
Zalrsc and Zaamo extensions; `"zalrsc"` and `"zaamo"`) are also enabled.
Likewise, if the F extension (`"f"`) is enabled, one of its dependencies
(the Zicsr extension `"zicsr"`) is also enabled.

Source: [`riscv.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/riscv.rs#L3).
