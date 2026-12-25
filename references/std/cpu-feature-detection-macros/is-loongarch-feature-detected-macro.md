# `std::arch::is_loongarch_feature_detected` macro

```rust
macro_rules! is_loongarch_feature_detected {
    ("32s") => { ... };
    ("f") => { ... };
    ("d") => { ... };
    ("frecipe") => { ... };
    ("div32") => { ... };
    ("lsx") => { ... };
    ("lasx") => { ... };
    ("lam-bh") => { ... };
    ("lamcas") => { ... };
    ("ld-seq-sa") => { ... };
    ("scq") => { ... };
    ("lbt") => { ... };
    ("lvz") => { ... };
    ("ual") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

`std::arch::is_loongarch_feature_detected`. Stable since 1.89.0. Available with `cfg(any(target_arch = "loongarch32", target_arch = "loongarch64"))`.

Check for the presence of a CPU feature at runtime.

When the feature is known to be enabled at compile time (e.g. via `-Ctarget-feature`)
the macro expands to `true`.

Supported arguments are:

* `"32s"`
* `"f"`
* `"d"`
* `"frecipe"`
* `"div32"`
* `"lsx"`
* `"lasx"`
* `"lam-bh"`
* `"lamcas"`
* `"ld-seq-sa"`
* `"scq"`
* `"lbt"`
* `"lvz"`
* `"ual"`

Source: [`loongarch.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/loongarch.rs#L3).
