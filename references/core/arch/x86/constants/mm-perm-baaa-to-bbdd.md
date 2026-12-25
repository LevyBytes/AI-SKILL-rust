# `_MM_PERM_BAAA` to `_MM_PERM_BBDD`: shuffle controls that start with `BA` or `BB`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_BA_*` constants

```rust
pub const _MM_PERM_BAAA: _MM_PERM_ENUM = 0x40;

pub const _MM_PERM_BAAB: _MM_PERM_ENUM = 0x41;

pub const _MM_PERM_BAAC: _MM_PERM_ENUM = 0x42;

pub const _MM_PERM_BAAD: _MM_PERM_ENUM = 0x43;

pub const _MM_PERM_BABA: _MM_PERM_ENUM = 0x44;

pub const _MM_PERM_BABB: _MM_PERM_ENUM = 0x45;

pub const _MM_PERM_BABC: _MM_PERM_ENUM = 0x46;

pub const _MM_PERM_BABD: _MM_PERM_ENUM = 0x47;

pub const _MM_PERM_BACA: _MM_PERM_ENUM = 0x48;

pub const _MM_PERM_BACB: _MM_PERM_ENUM = 0x49;

pub const _MM_PERM_BACC: _MM_PERM_ENUM = 0x4A;

pub const _MM_PERM_BACD: _MM_PERM_ENUM = 0x4B;

pub const _MM_PERM_BADA: _MM_PERM_ENUM = 0x4C;

pub const _MM_PERM_BADB: _MM_PERM_ENUM = 0x4D;

pub const _MM_PERM_BADC: _MM_PERM_ENUM = 0x4E;

pub const _MM_PERM_BADD: _MM_PERM_ENUM = 0x4F;
```

## `_MM_PERM_BB_*` constants

```rust
pub const _MM_PERM_BBAA: _MM_PERM_ENUM = 0x50;

pub const _MM_PERM_BBAB: _MM_PERM_ENUM = 0x51;

pub const _MM_PERM_BBAC: _MM_PERM_ENUM = 0x52;

pub const _MM_PERM_BBAD: _MM_PERM_ENUM = 0x53;

pub const _MM_PERM_BBBA: _MM_PERM_ENUM = 0x54;

pub const _MM_PERM_BBBB: _MM_PERM_ENUM = 0x55;

pub const _MM_PERM_BBBC: _MM_PERM_ENUM = 0x56;

pub const _MM_PERM_BBBD: _MM_PERM_ENUM = 0x57;

pub const _MM_PERM_BBCA: _MM_PERM_ENUM = 0x58;

pub const _MM_PERM_BBCB: _MM_PERM_ENUM = 0x59;

pub const _MM_PERM_BBCC: _MM_PERM_ENUM = 0x5A;

pub const _MM_PERM_BBCD: _MM_PERM_ENUM = 0x5B;

pub const _MM_PERM_BBDA: _MM_PERM_ENUM = 0x5C;

pub const _MM_PERM_BBDB: _MM_PERM_ENUM = 0x5D;

pub const _MM_PERM_BBDC: _MM_PERM_ENUM = 0x5E;

pub const _MM_PERM_BBDD: _MM_PERM_ENUM = 0x5F;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43805).
