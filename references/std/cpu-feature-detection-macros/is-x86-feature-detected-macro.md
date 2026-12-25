# `std::arch::is_x86_feature_detected` macro

```rust
macro_rules! is_x86_feature_detected {
    ("aes") => { ... };
    ("pclmulqdq") => { ... };
    ("rdrand") => { ... };
    ("rdseed") => { ... };
    ("tsc") => { ... };
    ("mmx") => { ... };
    ("sse") => { ... };
    ("sse2") => { ... };
    ("sse3") => { ... };
    ("ssse3") => { ... };
    ("sse4.1") => { ... };
    ("sse4.2") => { ... };
    ("sse4a") => { ... };
    ("sha") => { ... };
    ("avx") => { ... };
    ("avx2") => { ... };
    ("sha512") => { ... };
    ("sm3") => { ... };
    ("sm4") => { ... };
    ("avx512f") => { ... };
    ("avx512cd") => { ... };
    ("avx512er") => { ... };
    ("avx512pf") => { ... };
    ("avx512bw") => { ... };
    ("avx512dq") => { ... };
    ("avx512vl") => { ... };
    ("avx512ifma") => { ... };
    ("avx512vbmi") => { ... };
    ("avx512vpopcntdq") => { ... };
    ("avx512vbmi2") => { ... };
    ("gfni") => { ... };
    ("vaes") => { ... };
    ("vpclmulqdq") => { ... };
    ("avx512vnni") => { ... };
    ("avx512bitalg") => { ... };
    ("avx512bf16") => { ... };
    ("avx512vp2intersect") => { ... };
    ("avx512fp16") => { ... };
    ("avxifma") => { ... };
    ("avxneconvert") => { ... };
    ("avxvnni") => { ... };
    ("avxvnniint16") => { ... };
    ("avxvnniint8") => { ... };
    ("amx-tile") => { ... };
    ("amx-int8") => { ... };
    ("amx-bf16") => { ... };
    ("amx-fp16") => { ... };
    ("amx-complex") => { ... };
    ("amx-avx512") => { ... };
    ("amx-fp8") => { ... };
    ("amx-movrs") => { ... };
    ("apxf") => { ... };
    ("avx10.1") => { ... };
    ("avx10.2") => { ... };
    ("f16c") => { ... };
    ("fma") => { ... };
    ("bmi1") => { ... };
    ("bmi2") => { ... };
    ("lzcnt") => { ... };
    ("tbm") => { ... };
    ("popcnt") => { ... };
    ("fxsr") => { ... };
    ("xsave") => { ... };
    ("xsaveopt") => { ... };
    ("xsaves") => { ... };
    ("xsavec") => { ... };
    ("cmpxchg16b") => { ... };
    ("clflushopt") => { ... };
    ("kl") => { ... };
    ("widekl") => { ... };
    ("adx") => { ... };
    ("rtm") => { ... };
    ("movbe") => { ... };
    ("movrs") => { ... };
    ("ermsb") => { ... };
    ("xop") => { ... };
    ("abm") => { ... };
    ("avx512gfni") => { ... };
    ("avx512vaes") => { ... };
```

```rust
    ("avx512vpclmulqdq") => { ... };
    ($t:tt,) => { ... };
    ($t:tt) => { ... };
}
```

Source: [`x86.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/x86.rs#L18).
