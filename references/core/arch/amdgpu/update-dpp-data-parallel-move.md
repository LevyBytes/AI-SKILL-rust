# AMD GPU data-parallel move: `update_dpp`

AMD GPU intrinsics, `std::arch::amdgpu`. Nightly-only: `stdarch_amdgpu`.

## `update_dpp`

````rust
/// The `update_dpp` intrinsic represents the `update.dpp` operation in AMDGPU.
/// It takes an old value, a source operand, a DPP control operand, a row mask, a bank mask, and a bound control.
/// This operation is equivalent to a sequence of `v_mov_b32` operations.
///
/// `llvm.amdgcn.update.dpp.i32 <old> <src> <dpp_ctrl> <row_mask> <bank_mask> <bound_ctrl>`
/// Should be equivalent to:
/// ```asm
/// v_mov_b32 <dest> <old>
/// v_mov_b32 <dest> <src> <dpp_ctrl> <row_mask> <bank_mask> <bound_ctrl>
/// ```
///
/// This intrinsic does not behave like a normal function call; it is a "[convergent]" operation and as such has non-standard control-flow effects which need special treatment by the language.
/// Rust currently does not properly support convergent operations.
/// This operation is hence provided on a best-effort basis.
/// Using it may result in incorrect code under some circumstances.
///
/// [convergent]: https://llvm.org/docs/ConvergentOperations.html
pub unsafe fn update_dpp<const DPP_CTRL: u32, const ROW_MASK: u32, const BANK_MASK: u32, const BOUND_CONTROL: bool>(
    old: u32,
    src: u32,
) -> u32;
````

Source: [`amdgpu`](https://github.com/rust-lang/rust/blob/1.100.1/library/stdarch/crates/core_arch/src/amdgpu/mod.rs#L681).
