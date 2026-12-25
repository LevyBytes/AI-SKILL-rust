# `_MM_PERM_CAAA` to `_MM_PERM_CBDD`: shuffle controls that start with `CA` or `CB`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_CA_*` constants

```rust
pub const _MM_PERM_CAAA: _MM_PERM_ENUM = 0x80;

pub const _MM_PERM_CAAB: _MM_PERM_ENUM = 0x81;

pub const _MM_PERM_CAAC: _MM_PERM_ENUM = 0x82;

pub const _MM_PERM_CAAD: _MM_PERM_ENUM = 0x83;

pub const _MM_PERM_CABA: _MM_PERM_ENUM = 0x84;

pub const _MM_PERM_CABB: _MM_PERM_ENUM = 0x85;

pub const _MM_PERM_CABC: _MM_PERM_ENUM = 0x86;

pub const _MM_PERM_CABD: _MM_PERM_ENUM = 0x87;

pub const _MM_PERM_CACA: _MM_PERM_ENUM = 0x88;

pub const _MM_PERM_CACB: _MM_PERM_ENUM = 0x89;

pub const _MM_PERM_CACC: _MM_PERM_ENUM = 0x8A;

pub const _MM_PERM_CACD: _MM_PERM_ENUM = 0x8B;

pub const _MM_PERM_CADA: _MM_PERM_ENUM = 0x8C;

pub const _MM_PERM_CADB: _MM_PERM_ENUM = 0x8D;

pub const _MM_PERM_CADC: _MM_PERM_ENUM = 0x8E;

pub const _MM_PERM_CADD: _MM_PERM_ENUM = 0x8F;
```

## `_MM_PERM_CB_*` constants

```rust
pub const _MM_PERM_CBAA: _MM_PERM_ENUM = 0x90;

pub const _MM_PERM_CBAB: _MM_PERM_ENUM = 0x91;

pub const _MM_PERM_CBAC: _MM_PERM_ENUM = 0x92;

pub const _MM_PERM_CBAD: _MM_PERM_ENUM = 0x93;

pub const _MM_PERM_CBBA: _MM_PERM_ENUM = 0x94;

pub const _MM_PERM_CBBB: _MM_PERM_ENUM = 0x95;

pub const _MM_PERM_CBBC: _MM_PERM_ENUM = 0x96;

pub const _MM_PERM_CBBD: _MM_PERM_ENUM = 0x97;

pub const _MM_PERM_CBCA: _MM_PERM_ENUM = 0x98;

pub const _MM_PERM_CBCB: _MM_PERM_ENUM = 0x99;

pub const _MM_PERM_CBCC: _MM_PERM_ENUM = 0x9A;

pub const _MM_PERM_CBCD: _MM_PERM_ENUM = 0x9B;

pub const _MM_PERM_CBDA: _MM_PERM_ENUM = 0x9C;

pub const _MM_PERM_CBDB: _MM_PERM_ENUM = 0x9D;

pub const _MM_PERM_CBDC: _MM_PERM_ENUM = 0x9E;

pub const _MM_PERM_CBDD: _MM_PERM_ENUM = 0x9F;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43933).
