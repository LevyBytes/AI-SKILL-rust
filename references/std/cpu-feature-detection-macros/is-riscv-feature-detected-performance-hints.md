# `is_riscv_feature_detected!`: performance hints for unaligned access

## Performance Hints

The two features below define performance hints for unaligned
scalar/vector memory accesses, respectively.  If enabled, it denotes that
corresponding unaligned memory access is reasonably fast.

* `"unaligned-scalar-mem"`
  * Runtime detection requires Linux kernel version 6.4 or later.
* `"unaligned-vector-mem"`
  * Runtime detection requires Linux kernel version 6.13 or later.

Source: [`riscv.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/riscv.rs#L3).
