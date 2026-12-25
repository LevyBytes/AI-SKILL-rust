# Unstable library features: intrinsics, optimizer hints and debugging aids

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `autodiff` | `macros::builtin::autodiff_reverse`, `autodiff`, `macros::builtin::autodiff_forward` | [#124509](https://github.com/rust-lang/rust/issues/124509) |
| `breakpoint` | `arch::breakpoint` | [#133724](https://github.com/rust-lang/rust/issues/133724) |
| `const_eval_select` | no public item | [#124625](https://github.com/rust-lang/rust/issues/124625) |
| `const_select_unpredictable` | no public item | [#145938](https://github.com/rust-lang/rust/issues/145938) |
| `core_intrinsics` | `intrinsics::simd::simd_ge`, `intrinsics::integer_max`, `intrinsics::cos::Dispatch` and 319 more | none |
| `core_intrinsics_fallbacks` | `i16::carrying_mul_add`, `u128::carrying_mul_add`, `u16::disjoint_bitor` and 63 more | none |
| `hint_must_use` | `hint::must_use` | [#94745](https://github.com/rust-lang/rust/issues/94745) |
| `hint_prefetch` | `hint::prefetch_read`, `Locality::eq`, `hint::prefetch_read_non_temporal` and 7 more | [#146941](https://github.com/rust-lang/rust/issues/146941) |
| `likely_unlikely` | `hint::likely`, `hint::unlikely` | [#151619](https://github.com/rust-lang/rust/issues/151619) |
| `profiling_marker_api` | `profiling`, `profiling::compiler_move`, `profiling::compiler_copy` | [#148197](https://github.com/rust-lang/rust/issues/148197) |
| `return_address` | `arch::return_address` | [#154966](https://github.com/rust-lang/rust/issues/154966) |
| `ub_checks` | `assert_unsafe_precondition`, `ub_checks` | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
