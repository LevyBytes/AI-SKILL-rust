# `_MM_PERM_DAAA` to `_MM_PERM_DBDD`: shuffle controls that start with `DA` or `DB`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_DA_*` constants

```rust
pub const _MM_PERM_DAAA: _MM_PERM_ENUM = 0xC0;

pub const _MM_PERM_DAAB: _MM_PERM_ENUM = 0xC1;

pub const _MM_PERM_DAAC: _MM_PERM_ENUM = 0xC2;

pub const _MM_PERM_DAAD: _MM_PERM_ENUM = 0xC3;

pub const _MM_PERM_DABA: _MM_PERM_ENUM = 0xC4;

pub const _MM_PERM_DABB: _MM_PERM_ENUM = 0xC5;

pub const _MM_PERM_DABC: _MM_PERM_ENUM = 0xC6;

pub const _MM_PERM_DABD: _MM_PERM_ENUM = 0xC7;

pub const _MM_PERM_DACA: _MM_PERM_ENUM = 0xC8;

pub const _MM_PERM_DACB: _MM_PERM_ENUM = 0xC9;

pub const _MM_PERM_DACC: _MM_PERM_ENUM = 0xCA;

pub const _MM_PERM_DACD: _MM_PERM_ENUM = 0xCB;

pub const _MM_PERM_DADA: _MM_PERM_ENUM = 0xCC;

pub const _MM_PERM_DADB: _MM_PERM_ENUM = 0xCD;

pub const _MM_PERM_DADC: _MM_PERM_ENUM = 0xCE;

pub const _MM_PERM_DADD: _MM_PERM_ENUM = 0xCF;
```

## `_MM_PERM_DB_*` constants

```rust
pub const _MM_PERM_DBAA: _MM_PERM_ENUM = 0xD0;

pub const _MM_PERM_DBAB: _MM_PERM_ENUM = 0xD1;

pub const _MM_PERM_DBAC: _MM_PERM_ENUM = 0xD2;

pub const _MM_PERM_DBAD: _MM_PERM_ENUM = 0xD3;

pub const _MM_PERM_DBBA: _MM_PERM_ENUM = 0xD4;

pub const _MM_PERM_DBBB: _MM_PERM_ENUM = 0xD5;

pub const _MM_PERM_DBBC: _MM_PERM_ENUM = 0xD6;

pub const _MM_PERM_DBBD: _MM_PERM_ENUM = 0xD7;

pub const _MM_PERM_DBCA: _MM_PERM_ENUM = 0xD8;

pub const _MM_PERM_DBCB: _MM_PERM_ENUM = 0xD9;

pub const _MM_PERM_DBCC: _MM_PERM_ENUM = 0xDA;

pub const _MM_PERM_DBCD: _MM_PERM_ENUM = 0xDB;

pub const _MM_PERM_DBDA: _MM_PERM_ENUM = 0xDC;

pub const _MM_PERM_DBDB: _MM_PERM_ENUM = 0xDD;

pub const _MM_PERM_DBDC: _MM_PERM_ENUM = 0xDE;

pub const _MM_PERM_DBDD: _MM_PERM_ENUM = 0xDF;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L44061).
