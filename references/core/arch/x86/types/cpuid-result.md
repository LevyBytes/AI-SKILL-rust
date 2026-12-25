# `CpuidResult`: the `eax`, `ebx`, `ecx` and `edx` registers

Vector and register types of `std::arch::x86` and `x86_64`. Stable since 1.89.0 unless an entry says otherwise.

## `CpuidResult`

```rust
/// Result of the `cpuid` instruction.
// Stable since 1.27.0
pub struct CpuidResult {
    /// EAX register.
    pub eax: u32,
    /// EBX register.
    pub ebx: u32,
    /// ECX register.
    pub ecx: u32,
    /// EDX register.
    pub edx: u32,
}
// Implements Copy, Clone, Debug, Eq, Ord, StructuralPartialEq, PartialEq, PartialOrd
```

Source: [`cpuid.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/x86/cpuid.rs#L13).
