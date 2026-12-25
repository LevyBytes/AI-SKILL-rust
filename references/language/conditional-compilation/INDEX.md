# Conditional compilation

- Open when combining several `cfg` conditions, or when an empty `all()` or `any()` gives a surprising result. [Conditional compilation: configuration predicates with `all`, `any` and `not`](configuration-predicates.md).
- Open when an item, field, statement or expression should exist only in some builds. [Forms of conditional compilation: the `cfg` attribute](the-cfg-attribute.md).
- Open when a `derive`, `path` or other attribute should be applied only in some builds. [The `cfg_attr` attribute](the-cfg-attr-attribute.md).
- Open when a condition about the build should be a `true` or `false` value inside an expression. [The `cfg` macro](the-cfg-macro.md).
- Open when choosing one of several code variants by platform or feature, with a fallback arm. [The `cfg_select` macro](the-cfg-select-macro.md).
- Open when defining a custom option or a Cargo `feature` flag, or when listing the values the compiler sets for a target. [Set configuration options: compiler-set and `--cfg` options](set-configuration-options.md).
- Open when code differs by CPU, by byte order, or between 32-bit and 64-bit platforms. [`target_arch`, `target_endian` and `target_pointer_width`](target-arch-endian-and-pointer-width.md).
- Open when compiling code only if a CPU extension such as `avx2` or the `crt-static` setting is enabled for the build. [`target_feature` as a configuration option](target-feature.md).
- Open when code differs between Linux, macOS, Windows, WebAssembly or other platforms. [`target_os`, `target_family`, `unix` and `windows`](target-os-target-family-unix-and-windows.md).
- Open when the operating system alone does not decide, such as `gnu` against `musl` or `msvc`, or when a value such as `eabihf` must be tested. [`target_env`, `target_abi` and `target_vendor`](target-env-target-abi-and-target-vendor.md).
- Open when portable code uses `AtomicU64` or another width that some platforms lack or align differently. [`target_has_atomic` and `target_has_atomic_primitive_alignment`](target-has-atomic.md).
- Open when code differs by build mode, such as unit test builds, unoptimized builds or `panic = "abort"`. [`test`, `debug_assertions`, `proc_macro` and `panic`](test-debug-assertions-proc-macro-and-panic.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
