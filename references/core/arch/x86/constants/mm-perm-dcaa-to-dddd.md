# `_MM_PERM_DCAA` to `_MM_PERM_DDDD`: shuffle controls that start with `DC` or `DD`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_DC_*` constants

```rust
pub const _MM_PERM_DCAA: _MM_PERM_ENUM = 0xE0;

pub const _MM_PERM_DCAB: _MM_PERM_ENUM = 0xE1;

pub const _MM_PERM_DCAC: _MM_PERM_ENUM = 0xE2;

pub const _MM_PERM_DCAD: _MM_PERM_ENUM = 0xE3;

pub const _MM_PERM_DCBA: _MM_PERM_ENUM = 0xE4;

pub const _MM_PERM_DCBB: _MM_PERM_ENUM = 0xE5;

pub const _MM_PERM_DCBC: _MM_PERM_ENUM = 0xE6;

pub const _MM_PERM_DCBD: _MM_PERM_ENUM = 0xE7;

pub const _MM_PERM_DCCA: _MM_PERM_ENUM = 0xE8;

pub const _MM_PERM_DCCB: _MM_PERM_ENUM = 0xE9;

pub const _MM_PERM_DCCC: _MM_PERM_ENUM = 0xEA;

pub const _MM_PERM_DCCD: _MM_PERM_ENUM = 0xEB;

pub const _MM_PERM_DCDA: _MM_PERM_ENUM = 0xEC;

pub const _MM_PERM_DCDB: _MM_PERM_ENUM = 0xED;

pub const _MM_PERM_DCDC: _MM_PERM_ENUM = 0xEE;

pub const _MM_PERM_DCDD: _MM_PERM_ENUM = 0xEF;
```

## `_MM_PERM_DD_*` constants

```rust
pub const _MM_PERM_DDAA: _MM_PERM_ENUM = 0xF0;

pub const _MM_PERM_DDAB: _MM_PERM_ENUM = 0xF1;

pub const _MM_PERM_DDAC: _MM_PERM_ENUM = 0xF2;

pub const _MM_PERM_DDAD: _MM_PERM_ENUM = 0xF3;

pub const _MM_PERM_DDBA: _MM_PERM_ENUM = 0xF4;

pub const _MM_PERM_DDBB: _MM_PERM_ENUM = 0xF5;

pub const _MM_PERM_DDBC: _MM_PERM_ENUM = 0xF6;

pub const _MM_PERM_DDBD: _MM_PERM_ENUM = 0xF7;

pub const _MM_PERM_DDCA: _MM_PERM_ENUM = 0xF8;

pub const _MM_PERM_DDCB: _MM_PERM_ENUM = 0xF9;

pub const _MM_PERM_DDCC: _MM_PERM_ENUM = 0xFA;

pub const _MM_PERM_DDCD: _MM_PERM_ENUM = 0xFB;

pub const _MM_PERM_DDDA: _MM_PERM_ENUM = 0xFC;

pub const _MM_PERM_DDDB: _MM_PERM_ENUM = 0xFD;

pub const _MM_PERM_DDDC: _MM_PERM_ENUM = 0xFE;

pub const _MM_PERM_DDDD: _MM_PERM_ENUM = 0xFF;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L44125).
