# `std::arch::detect_feature` macro

```rust
macro_rules! detect_feature {
    ($feature:tt, $feature_lit:tt) => { ... };
    ($feature:tt, $feature_lit:tt : $($target_feature_lit:tt),*) => { ... };
    ($feature:tt, $feature_lit:tt, without cfg check: true) => { ... };
}
```

`std::arch::detect_feature`. Nightly-only: `stdarch_internal`.

Source: [`macros.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/macros.rs#L4).
