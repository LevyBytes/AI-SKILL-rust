# `_MM_PERM_CCAA` to `_MM_PERM_CDDD`: shuffle controls that start with `CC` or `CD`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_CC_*` constants

```rust
pub const _MM_PERM_CCAA: _MM_PERM_ENUM = 0xA0;

pub const _MM_PERM_CCAB: _MM_PERM_ENUM = 0xA1;

pub const _MM_PERM_CCAC: _MM_PERM_ENUM = 0xA2;

pub const _MM_PERM_CCAD: _MM_PERM_ENUM = 0xA3;

pub const _MM_PERM_CCBA: _MM_PERM_ENUM = 0xA4;

pub const _MM_PERM_CCBB: _MM_PERM_ENUM = 0xA5;

pub const _MM_PERM_CCBC: _MM_PERM_ENUM = 0xA6;

pub const _MM_PERM_CCBD: _MM_PERM_ENUM = 0xA7;

pub const _MM_PERM_CCCA: _MM_PERM_ENUM = 0xA8;

pub const _MM_PERM_CCCB: _MM_PERM_ENUM = 0xA9;

pub const _MM_PERM_CCCC: _MM_PERM_ENUM = 0xAA;

pub const _MM_PERM_CCCD: _MM_PERM_ENUM = 0xAB;

pub const _MM_PERM_CCDA: _MM_PERM_ENUM = 0xAC;

pub const _MM_PERM_CCDB: _MM_PERM_ENUM = 0xAD;

pub const _MM_PERM_CCDC: _MM_PERM_ENUM = 0xAE;

pub const _MM_PERM_CCDD: _MM_PERM_ENUM = 0xAF;
```

## `_MM_PERM_CD_*` constants

```rust
pub const _MM_PERM_CDAA: _MM_PERM_ENUM = 0xB0;

pub const _MM_PERM_CDAB: _MM_PERM_ENUM = 0xB1;

pub const _MM_PERM_CDAC: _MM_PERM_ENUM = 0xB2;

pub const _MM_PERM_CDAD: _MM_PERM_ENUM = 0xB3;

pub const _MM_PERM_CDBA: _MM_PERM_ENUM = 0xB4;

pub const _MM_PERM_CDBB: _MM_PERM_ENUM = 0xB5;

pub const _MM_PERM_CDBC: _MM_PERM_ENUM = 0xB6;

pub const _MM_PERM_CDBD: _MM_PERM_ENUM = 0xB7;

pub const _MM_PERM_CDCA: _MM_PERM_ENUM = 0xB8;

pub const _MM_PERM_CDCB: _MM_PERM_ENUM = 0xB9;

pub const _MM_PERM_CDCC: _MM_PERM_ENUM = 0xBA;

pub const _MM_PERM_CDCD: _MM_PERM_ENUM = 0xBB;

pub const _MM_PERM_CDDA: _MM_PERM_ENUM = 0xBC;

pub const _MM_PERM_CDDB: _MM_PERM_ENUM = 0xBD;

pub const _MM_PERM_CDDC: _MM_PERM_ENUM = 0xBE;

pub const _MM_PERM_CDDD: _MM_PERM_ENUM = 0xBF;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43997).
