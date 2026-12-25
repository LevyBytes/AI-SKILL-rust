# `_MM_PERM_BCAA` to `_MM_PERM_BDDD`: shuffle controls that start with `BC` or `BD`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_BC_*` constants

```rust
pub const _MM_PERM_BCAA: _MM_PERM_ENUM = 0x60;

pub const _MM_PERM_BCAB: _MM_PERM_ENUM = 0x61;

pub const _MM_PERM_BCAC: _MM_PERM_ENUM = 0x62;

pub const _MM_PERM_BCAD: _MM_PERM_ENUM = 0x63;

pub const _MM_PERM_BCBA: _MM_PERM_ENUM = 0x64;

pub const _MM_PERM_BCBB: _MM_PERM_ENUM = 0x65;

pub const _MM_PERM_BCBC: _MM_PERM_ENUM = 0x66;

pub const _MM_PERM_BCBD: _MM_PERM_ENUM = 0x67;

pub const _MM_PERM_BCCA: _MM_PERM_ENUM = 0x68;

pub const _MM_PERM_BCCB: _MM_PERM_ENUM = 0x69;

pub const _MM_PERM_BCCC: _MM_PERM_ENUM = 0x6A;

pub const _MM_PERM_BCCD: _MM_PERM_ENUM = 0x6B;

pub const _MM_PERM_BCDA: _MM_PERM_ENUM = 0x6C;

pub const _MM_PERM_BCDB: _MM_PERM_ENUM = 0x6D;

pub const _MM_PERM_BCDC: _MM_PERM_ENUM = 0x6E;

pub const _MM_PERM_BCDD: _MM_PERM_ENUM = 0x6F;
```

## `_MM_PERM_BD_*` constants

```rust
pub const _MM_PERM_BDAA: _MM_PERM_ENUM = 0x70;

pub const _MM_PERM_BDAB: _MM_PERM_ENUM = 0x71;

pub const _MM_PERM_BDAC: _MM_PERM_ENUM = 0x72;

pub const _MM_PERM_BDAD: _MM_PERM_ENUM = 0x73;

pub const _MM_PERM_BDBA: _MM_PERM_ENUM = 0x74;

pub const _MM_PERM_BDBB: _MM_PERM_ENUM = 0x75;

pub const _MM_PERM_BDBC: _MM_PERM_ENUM = 0x76;

pub const _MM_PERM_BDBD: _MM_PERM_ENUM = 0x77;

pub const _MM_PERM_BDCA: _MM_PERM_ENUM = 0x78;

pub const _MM_PERM_BDCB: _MM_PERM_ENUM = 0x79;

pub const _MM_PERM_BDCC: _MM_PERM_ENUM = 0x7A;

pub const _MM_PERM_BDCD: _MM_PERM_ENUM = 0x7B;

pub const _MM_PERM_BDDA: _MM_PERM_ENUM = 0x7C;

pub const _MM_PERM_BDDB: _MM_PERM_ENUM = 0x7D;

pub const _MM_PERM_BDDC: _MM_PERM_ENUM = 0x7E;

pub const _MM_PERM_BDDD: _MM_PERM_ENUM = 0x7F;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43869).
