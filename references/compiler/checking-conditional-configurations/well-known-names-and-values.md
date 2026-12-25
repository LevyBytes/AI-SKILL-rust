# Well known names and values that `--check-cfg` accepts without a declaration

`rustc` maintains a list of well-known names and their corresponding values in order to avoid
the need to specify them manually.

Well known names and values are implicitly added as long as at least one `--check-cfg` argument
is present.

As of `2026-08-11T`, the list of known names is as follows:

 - `clippy`
 - `debug_assertions`
 - `doc`
 - `doctest`
 - `fmt_debug`
 - `miri`
 - `overflow_checks`
 - `panic`
 - `proc_macro`
 - `relocation_model`
 - `rust_analyzer`
 - `rustfmt`
 - `sanitize`
 - `sanitizer_cfi_generalize_pointers`
 - `sanitizer_cfi_normalize_integers`
 - `target_abi`
 - `target_arch`
 - `target_endian`
 - `target_env`
 - `target_family`
 - `target_object_format`
 - `target_feature`
 - `target_has_atomic`
 - `target_has_atomic_primitive_alignment`
 - `target_has_atomic_load_store`
 - `target_os`
 - `target_pointer_width`
 - `target_thread_local`
 - `target_vendor`
 - `ub_checks`
 - `contract_checks`
 - `unix`
 - `windows`

> Starting with 1.85.0, the `test` cfg is considered to be a "userspace" config
> despite being also set by `rustc` and should be managed by the build system itself.

Like with `values(any())`, well known names checking can be disabled by passing `cfg(any())`
as argument to `--check-cfg`.

Source: [`check-cfg`](https://doc.rust-lang.org/1.100.1/rustc/check-cfg.html#well-known-names-and-values).
