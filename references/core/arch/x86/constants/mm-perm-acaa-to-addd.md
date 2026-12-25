# `_MM_PERM_ACAA` to `_MM_PERM_ADDD`: shuffle controls that start with `AC` or `AD`

Constants of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `_MM_PERM_AC_*` constants

```rust
pub const _MM_PERM_ACAA: _MM_PERM_ENUM = 0x20;

pub const _MM_PERM_ACAB: _MM_PERM_ENUM = 0x21;

pub const _MM_PERM_ACAC: _MM_PERM_ENUM = 0x22;

pub const _MM_PERM_ACAD: _MM_PERM_ENUM = 0x23;

pub const _MM_PERM_ACBA: _MM_PERM_ENUM = 0x24;

pub const _MM_PERM_ACBB: _MM_PERM_ENUM = 0x25;

pub const _MM_PERM_ACBC: _MM_PERM_ENUM = 0x26;

pub const _MM_PERM_ACBD: _MM_PERM_ENUM = 0x27;

pub const _MM_PERM_ACCA: _MM_PERM_ENUM = 0x28;

pub const _MM_PERM_ACCB: _MM_PERM_ENUM = 0x29;

pub const _MM_PERM_ACCC: _MM_PERM_ENUM = 0x2A;

pub const _MM_PERM_ACCD: _MM_PERM_ENUM = 0x2B;

pub const _MM_PERM_ACDA: _MM_PERM_ENUM = 0x2C;

pub const _MM_PERM_ACDB: _MM_PERM_ENUM = 0x2D;

pub const _MM_PERM_ACDC: _MM_PERM_ENUM = 0x2E;

pub const _MM_PERM_ACDD: _MM_PERM_ENUM = 0x2F;
```

## `_MM_PERM_AD_*` constants

```rust
pub const _MM_PERM_ADAA: _MM_PERM_ENUM = 0x30;

pub const _MM_PERM_ADAB: _MM_PERM_ENUM = 0x31;

pub const _MM_PERM_ADAC: _MM_PERM_ENUM = 0x32;

pub const _MM_PERM_ADAD: _MM_PERM_ENUM = 0x33;

pub const _MM_PERM_ADBA: _MM_PERM_ENUM = 0x34;

pub const _MM_PERM_ADBB: _MM_PERM_ENUM = 0x35;

pub const _MM_PERM_ADBC: _MM_PERM_ENUM = 0x36;

pub const _MM_PERM_ADBD: _MM_PERM_ENUM = 0x37;

pub const _MM_PERM_ADCA: _MM_PERM_ENUM = 0x38;

pub const _MM_PERM_ADCB: _MM_PERM_ENUM = 0x39;

pub const _MM_PERM_ADCC: _MM_PERM_ENUM = 0x3A;

pub const _MM_PERM_ADCD: _MM_PERM_ENUM = 0x3B;

pub const _MM_PERM_ADDA: _MM_PERM_ENUM = 0x3C;

pub const _MM_PERM_ADDB: _MM_PERM_ENUM = 0x3D;

pub const _MM_PERM_ADDC: _MM_PERM_ENUM = 0x3E;

pub const _MM_PERM_ADDD: _MM_PERM_ENUM = 0x3F;
```

Source: [`avx512f.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/avx512f.rs#L43741).
