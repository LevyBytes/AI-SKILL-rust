# `is_riscv_feature_detected!`: vector cryptography arms and how detection works

```rust
    ("zvksh") => { ... };
    ("zvkn") => { ... };
    ("zvknc") => { ... };
    ("zvkng") => { ... };
    ("zvks") => { ... };
    ("zvksc") => { ... };
    ("zvksg") => { ... };
    ("zvkt") => { ... };
    ("j") => { ... };
    ("p") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_riscv_feature_detected`. Stable since 1.78.0. Available with `cfg(any(target_arch = "riscv32", target_arch = "riscv64"))`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

RISC-V standard defined the base sets and the extension sets.
The base sets are RV32I, RV64I, RV32E or RV128I. Any RISC-V platform
must support one base set and/or multiple extension sets.

Any RISC-V standard instruction sets can be in state of either ratified,
frozen or draft. The version and status of current standard instruction
sets can be checked out from preface section of the [ISA manual](https://riscv.org/specifications/ratified/).

Platform may define and support their own custom instruction sets with
ISA prefix X. These sets are highly platform specific and should be
detected with their own platform support crates.

Source: [`riscv.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/riscv.rs#L3).
