# Unstable language features: ABIs, linkage and functions

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | What it allows | Tracking issue |
| --- | --- | --- |
| `abi_avr_interrupt` | Allows `extern "avr-interrupt" fn()` and `extern "avr-non-blocking-interrupt" fn()`. | [#69664](https://github.com/rust-lang/rust/issues/69664) |
| `abi_gpu_kernel` | Allows `extern "gpu-kernel" fn()`. | [#135467](https://github.com/rust-lang/rust/issues/135467) |
| `abi_riscv_interrupt` | Allows `extern "riscv-interrupt-m" fn()` and `extern "riscv-interrupt-s" fn()`. | [#111889](https://github.com/rust-lang/rust/issues/111889) |
| `abi_swift` | Allows `extern "Swift" fn()`. | [#156481](https://github.com/rust-lang/rust/issues/156481) |
| `abi_x86_interrupt` | Allows `extern "x86-interrupt" fn()`. | [#40180](https://github.com/rust-lang/rust/issues/40180) |
| `alloc_error_handler` | Allows defining an `#[alloc_error_handler]`. | [#51540](https://github.com/rust-lang/rust/issues/51540) |
| `asm_const_ptr` | Allows using `const` operands with pointer in inline assembly. | [#128464](https://github.com/rust-lang/rust/issues/128464) |
| `c_variadic_experimental_arch` | Allows defining c-variadic functions on targets where this feature has not yet undergone sufficient testing for stabilization. | [#155973](https://github.com/rust-lang/rust/issues/155973) |
| `const_c_variadic` | Allows defining and calling c-variadic functions in const contexts. | [#151787](https://github.com/rust-lang/rust/issues/151787) |
| `explicit_tail_calls` | Allows explicit tail calls via `become` expression. | [#112788](https://github.com/rust-lang/rust/issues/112788) |
| `extern_item_impls` | Externally implementable items | [#125418](https://github.com/rust-lang/rust/issues/125418) |
| `fn_align` | Allows using `#[align(...)]` on function items | [#82232](https://github.com/rust-lang/rust/issues/82232) |
| `fn_delegation` | Support delegating implementation of functions to other already implemented functions. | [#118212](https://github.com/rust-lang/rust/issues/118212) |
| `fn_static` | Traits for function pointers and items | [#148768](https://github.com/rust-lang/rust/issues/148768) |
| `global_registration` | Allows registering static items globally, possibly across crates, to iterate over at runtime. | [#125119](https://github.com/rust-lang/rust/issues/125119) |
| `instrument_fn` | Enable #[instrument\_fn] on function. | [#157081](https://github.com/rust-lang/rust/issues/157081) |
| `link_cfg` | Not described upstream | none |
| `link_enzyme_intrinsics` | Allows using `#[link_name="__enzyme_*"]`. | none |
| `link_llvm_intrinsics` | Allows using `#[link_name="llvm.*"]`. | [#29602](https://github.com/rust-lang/rust/issues/29602) |
| `linkage` | Allows using the `#[linkage = ".."]` attribute. | [#29603](https://github.com/rust-lang/rust/issues/29603) |
| `naked_functions_rustic_abi` | Allows using `#[naked]` on `extern "Rust"` functions. | [#138997](https://github.com/rust-lang/rust/issues/138997) |
| `needs_panic_runtime` | Allows declaring with `#![needs_panic_runtime]` that a panic runtime is needed. | [#32837](https://github.com/rust-lang/rust/issues/32837) |
| `no_core` | Allows `#![no_core]`. | [#29639](https://github.com/rust-lang/rust/issues/29639) |
| `optimize_attribute` | Allows using `#[optimize(X)]`. | [#54882](https://github.com/rust-lang/rust/issues/54882) |
| `panic_runtime` | Allows using the `#![panic_runtime]` attribute. | [#32837](https://github.com/rust-lang/rust/issues/32837) |
| `patchable_function_entry` | Allows specifying nop padding on functions for dynamic patching. | [#123115](https://github.com/rust-lang/rust/issues/123115) |
| `raw_dylib_elf` | Allows the use of raw-dylibs on ELF platforms | [#135694](https://github.com/rust-lang/rust/issues/135694) |
| `repr_simd` | Allows `repr(simd)` and importing the various simd intrinsics. | [#27731](https://github.com/rust-lang/rust/issues/27731) |
| `rust_cold_cc` | Allows `extern "rust-cold"`. | [#97544](https://github.com/rust-lang/rust/issues/97544) |
| `rust_preserve_none_cc` | Allows `extern "rust-preserve-none"`. | [#151401](https://github.com/rust-lang/rust/issues/151401) |
| `rust_tail_cc` | Allows `extern "tail"`. | [#157427](https://github.com/rust-lang/rust/issues/157427) |
| `simd_ffi` | Allows the use of SIMD types in functions declared in `extern` blocks. | [#27731](https://github.com/rust-lang/rust/issues/27731) |
| `splat` | Experimental "splatting" of function call arguments at the call site. e.g. `foo(a, b, c)` calls `#[rustc_splat] fn foo((a: A, b: B, c: C))`. | [#153629](https://github.com/rust-lang/rust/issues/153629) |
| `static_align` | Allows using `#[rustc_align_static(...)]` on static items. | [#146177](https://github.com/rust-lang/rust/issues/146177) |
| `thread_local` | Allows using `#[thread_local]` on `static` items. | [#29594](https://github.com/rust-lang/rust/issues/29594) |
| `unsized_fn_params` | Allows unsized fn parameters. | [#48055](https://github.com/rust-lang/rust/issues/48055) |
| `used_with_arg` | Allows using the `#[used(linker)]` (or `#[used(compiler)]`) attribute. | [#93798](https://github.com/rust-lang/rust/issues/93798) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/language-features.html), generated from source.
