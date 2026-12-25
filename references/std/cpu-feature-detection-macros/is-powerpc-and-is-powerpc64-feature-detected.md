# `is_powerpc_feature_detected!` and `is_powerpc64_feature_detected!`

## `is_powerpc_feature_detected!`

```rust
macro_rules! is_powerpc_feature_detected {
    ("altivec") => { ... };
    ("vsx") => { ... };
    ("power8") => { ... };
    ("power8-altivec") => { ... };
    ("power8-vector") => { ... };
    ("power8-crypto") => { ... };
    ("power9") => { ... };
    ("power9-altivec") => { ... };
    ("power9-vector") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_powerpc_feature_detected`. Nightly-only: `stdarch_powerpc_feature_detection`. Available with `cfg(target_arch = "powerpc")`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

## `is_powerpc64_feature_detected!`

```rust
macro_rules! is_powerpc64_feature_detected {
    ("altivec") => { ... };
    ("vsx") => { ... };
    ("power8") => { ... };
    ("power8-altivec") => { ... };
    ("power8-vector") => { ... };
    ("power8-crypto") => { ... };
    ("power9") => { ... };
    ("power9-altivec") => { ... };
    ("power9-vector") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_powerpc64_feature_detected`. Nightly-only: `stdarch_powerpc_feature_detection`. Available with `cfg(target_arch = "powerpc64")`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

Source: [`powerpc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/powerpc.rs#L3), [`powerpc64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/powerpc64.rs).
