# `is_mips_feature_detected!` and `is_mips64_feature_detected!`

## `is_mips_feature_detected!`

```rust
macro_rules! is_mips_feature_detected {
    ("msa") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_mips_feature_detected`. Nightly-only: `stdarch_mips_feature_detection`. Available with `cfg(target_arch = "mips")`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

## `is_mips64_feature_detected!`

```rust
macro_rules! is_mips64_feature_detected {
    ("msa") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_mips64_feature_detected`. Nightly-only: `stdarch_mips_feature_detection`. Available with `cfg(target_arch = "mips64")`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

Source: [`mips.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/mips.rs#L3), [`mips64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/mips64.rs).
