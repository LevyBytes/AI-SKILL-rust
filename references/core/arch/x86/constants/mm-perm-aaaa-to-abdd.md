# `_MM_PERM_AAAA` to `_MM_PERM_ABDD`: shuffle controls that start with `AA` or `AB`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_AA_*` constants

```rust
pub const _MM_PERM_AAAA: _MM_PERM_ENUM = 0x00;

pub const _MM_PERM_AAAB: _MM_PERM_ENUM = 0x01;

pub const _MM_PERM_AAAC: _MM_PERM_ENUM = 0x02;

pub const _MM_PERM_AAAD: _MM_PERM_ENUM = 0x03;

pub const _MM_PERM_AABA: _MM_PERM_ENUM = 0x04;

pub const _MM_PERM_AABB: _MM_PERM_ENUM = 0x05;

pub const _MM_PERM_AABC: _MM_PERM_ENUM = 0x06;

pub const _MM_PERM_AABD: _MM_PERM_ENUM = 0x07;

pub const _MM_PERM_AACA: _MM_PERM_ENUM = 0x08;

pub const _MM_PERM_AACB: _MM_PERM_ENUM = 0x09;

pub const _MM_PERM_AACC: _MM_PERM_ENUM = 0x0A;

pub const _MM_PERM_AACD: _MM_PERM_ENUM = 0x0B;

pub const _MM_PERM_AADA: _MM_PERM_ENUM = 0x0C;

pub const _MM_PERM_AADB: _MM_PERM_ENUM = 0x0D;

pub const _MM_PERM_AADC: _MM_PERM_ENUM = 0x0E;

pub const _MM_PERM_AADD: _MM_PERM_ENUM = 0x0F;
```

## `_MM_PERM_AB_*` constants

```rust
pub const _MM_PERM_ABAA: _MM_PERM_ENUM = 0x10;

pub const _MM_PERM_ABAB: _MM_PERM_ENUM = 0x11;

pub const _MM_PERM_ABAC: _MM_PERM_ENUM = 0x12;

pub const _MM_PERM_ABAD: _MM_PERM_ENUM = 0x13;

pub const _MM_PERM_ABBA: _MM_PERM_ENUM = 0x14;

pub const _MM_PERM_ABBB: _MM_PERM_ENUM = 0x15;

pub const _MM_PERM_ABBC: _MM_PERM_ENUM = 0x16;

pub const _MM_PERM_ABBD: _MM_PERM_ENUM = 0x17;

pub const _MM_PERM_ABCA: _MM_PERM_ENUM = 0x18;

pub const _MM_PERM_ABCB: _MM_PERM_ENUM = 0x19;

pub const _MM_PERM_ABCC: _MM_PERM_ENUM = 0x1A;

pub const _MM_PERM_ABCD: _MM_PERM_ENUM = 0x1B;

pub const _MM_PERM_ABDA: _MM_PERM_ENUM = 0x1C;

pub const _MM_PERM_ABDB: _MM_PERM_ENUM = 0x1D;

pub const _MM_PERM_ABDC: _MM_PERM_ENUM = 0x1E;

pub const _MM_PERM_ABDD: _MM_PERM_ENUM = 0x1F;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43677).
