# Unstable language features: `cfg` predicates

- Open when code must differ while AddressSanitizer, ThreadSanitizer or another sanitizer is on. [`cfg_sanitize` language feature](cfg-sanitize-feature.md).
- Open when code must differ by object file format, for example between `elf` and `mach-o` targets. [`cfg_target_object_format` language feature](cfg-target-object-format-feature.md).
- Open when code must differ by compiler version, with `#[cfg(version("..."))]`. [`cfg_version` language feature](cfg-version-feature.md).
- Open when nightly code or a feature-gate error involves `cfg` predicates, for example `cfg_contract_checks`, `cfg_target_has_atomic` and `cfg_ub_checks`. [Unstable language features: `cfg` predicates](cfg-options-features.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
