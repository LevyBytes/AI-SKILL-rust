# `std::arch::is_arm_feature_detected` macro

```rust
macro_rules! is_arm_feature_detected {
    ("neon") => { ... };
    ("pmull") => { ... };
    ("crc") => { ... };
    ("aes") => { ... };
    ("sha2") => { ... };
    ("i8mm") => { ... };
    ("dotprod") => { ... };
    ("v7") => { ... };
    ("vfp2") => { ... };
    ("vfp3") => { ... };
    ("vfp4") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_arm_feature_detected`. Nightly-only: `stdarch_arm_feature_detection`. Available with `cfg(target_arch = "arm")`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

Source: [`arm.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/arm.rs#L3).
