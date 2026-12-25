# Unstable language features: `cfg` predicates

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | What it allows | Tracking issue |
| --- | --- | --- |
| `cfg_contract_checks` | Allows the use of `#[cfg(contract_checks)` to check if contract checks are enabled. | [#128044](https://github.com/rust-lang/rust/issues/128044) |
| `cfg_overflow_checks` | Allows the use of `#[cfg(overflow_checks)` to check if integer overflow behaviour. | [#111466](https://github.com/rust-lang/rust/issues/111466) |
| `cfg_relocation_model` | Provides the relocation model information as cfg entry | [#114929](https://github.com/rust-lang/rust/issues/114929) |
| `cfg_sanitizer_cfi` | Allows `cfg(sanitizer_cfi_generalize_pointers)` and `cfg(sanitizer_cfi_normalize_integers)`. | [#89653](https://github.com/rust-lang/rust/issues/89653) |
| `cfg_target_compact` | Allows `cfg(target(abi = "..."))`. | [#96901](https://github.com/rust-lang/rust/issues/96901) |
| `cfg_target_has_atomic` | Allows `cfg(target_has_atomic_load_store = "...")`. | [#94039](https://github.com/rust-lang/rust/issues/94039) |
| `cfg_target_has_reliable_f16_f128` | Allows checking whether or not the backend correctly supports unstable float types. | none |
| `cfg_target_has_reliable_f16b` | Allows checking whether or not the backend correctly supports the unstable `f16b` type. | none |
| `cfg_target_has_threads` | Allows checking whether or not the target might have thread support. | none |
| `cfg_target_thread_local` | Allows `cfg(target_thread_local)`. | [#29594](https://github.com/rust-lang/rust/issues/29594) |
| `cfg_ub_checks` | Allows the use of `#[cfg(ub_checks)` to check if UB checks are enabled. | [#123499](https://github.com/rust-lang/rust/issues/123499) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/language-features.html), generated from source.
