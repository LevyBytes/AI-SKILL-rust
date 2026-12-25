# `_MM_CMPINT_*` integer compare predicates

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_CMPINT_*` constants

```rust
/// Equal
pub const _MM_CMPINT_EQ: _MM_CMPINT_ENUM = 0x00;

/// Less-than
pub const _MM_CMPINT_LT: _MM_CMPINT_ENUM = 0x01;

/// Less-than-or-equal
pub const _MM_CMPINT_LE: _MM_CMPINT_ENUM = 0x02;

/// False
pub const _MM_CMPINT_FALSE: _MM_CMPINT_ENUM = 0x03;

/// Not-equal
pub const _MM_CMPINT_NE: _MM_CMPINT_ENUM = 0x04;

/// Not less-than
pub const _MM_CMPINT_NLT: _MM_CMPINT_ENUM = 0x05;

/// Not less-than-or-equal
pub const _MM_CMPINT_NLE: _MM_CMPINT_ENUM = 0x06;

/// True
pub const _MM_CMPINT_TRUE: _MM_CMPINT_ENUM = 0x07;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43630).
