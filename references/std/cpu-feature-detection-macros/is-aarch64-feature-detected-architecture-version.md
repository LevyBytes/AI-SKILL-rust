# `is_aarch64_feature_detected!`: version arms and how detection works

```rust
    ("v8.5a") => { ... };
    ("v8.6a") => { ... };
    ("v8.7a") => { ... };
    ("v8.8a") => { ... };
    ("v8.9a") => { ... };
    ("v9.1a") => { ... };
    ("v9.2a") => { ... };
    ("v9.3a") => { ... };
    ("v9.4a") => { ... };
    ("v9.5a") => { ... };
    ("v9a") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_aarch64_feature_detected`. Stable since 1.60.0. Available with `cfg(any(target_arch = "aarch64", target_arch = "arm64ec"))`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

This macro takes one argument which is a string literal of the feature being tested for.
The feature names are mostly taken from their FEAT_* definitions in the [ARM Architecture
Reference Manual](https://developer.arm.com/documentation/ddi0487/latest).

Currently most features are only supported on linux-based platforms: on other platforms the
runtime check will always return `false`.

Source: [`aarch64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/aarch64.rs#L3).
