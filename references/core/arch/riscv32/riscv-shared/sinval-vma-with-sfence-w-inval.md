# RISC-V supervisor invalidation with separate fences: `sinval_vma*`, `sfence_w_inval` and `sfence_inval_ir`

RISC-V privileged, hint and hypervisor intrinsics, `std::arch::riscv32` and `riscv64`. Nightly-only: `riscv_ext_intrinsics`.

## `sinval_vma`

```rust
/// Invalidate supervisor translation cache for given virtual address and address space
///
/// This instruction invalidates any address-translation cache entries that an
/// `SFENCE.VMA` instruction with the same values of `vaddr` and `asid` would invalidate.
pub unsafe fn sinval_vma(vaddr: usize, asid: usize);
```

## `sinval_vma_vaddr`

```rust
/// Invalidate supervisor translation cache for given virtual address
///
/// This instruction invalidates any address-translation cache entries that an
/// `SFENCE.VMA` instruction with the same values of `vaddr` and `asid` would invalidate.
pub unsafe fn sinval_vma_vaddr(vaddr: usize);
```

## `sinval_vma_asid`

```rust
/// Invalidate supervisor translation cache for given address space
///
/// This instruction invalidates any address-translation cache entries that an
/// `SFENCE.VMA` instruction with the same values of `vaddr` and `asid` would invalidate.
pub unsafe fn sinval_vma_asid(asid: usize);
```

## `sinval_vma_all`

```rust
/// Invalidate supervisor translation cache for all address spaces and virtual addresses
///
/// This instruction invalidates any address-translation cache entries that an
/// `SFENCE.VMA` instruction with the same values of `vaddr` and `asid` would invalidate.
pub unsafe fn sinval_vma_all();
```

## `sfence_w_inval`

```rust
/// Generates the `SFENCE.W.INVAL` instruction
///
/// This instruction guarantees that any previous stores already visible to the current RISC-V hart
/// are ordered before subsequent `SINVAL.VMA` instructions executed by the same hart.
pub unsafe fn sfence_w_inval();
```

## `sfence_inval_ir`

```rust
/// Generates the `SFENCE.INVAL.IR` instruction
///
/// This instruction guarantees that any previous SINVAL.VMA instructions executed by the current hart
/// are ordered before subsequent implicit references by that hart to the memory-management data structures.
pub unsafe fn sfence_inval_ir();
```

Source: [`riscv_shared`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/riscv_shared/mod.rs#L153).
