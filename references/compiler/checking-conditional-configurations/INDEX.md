# Checking conditional configurations with `--check-cfg`

- Open when writing a `--check-cfg=cfg(...)` argument, including `values(none())`, `values(any())` and what the check covers. [Checking conditional configurations: specifying expected names and values with `--check-cfg`](specifying-expected-names-and-values.md).
- Open when checking whether a `cfg` name such as `unix`, `target_os` or `test` must be declared, or how to extend the built-in list. [Well known names and values that `--check-cfg` accepts without a declaration](well-known-names-and-values.md).
- Open when turning an existing `--cfg foo` or `--cfg foo="bar"` flag into the matching declaration. [Equivalence table with `--cfg`: the `--check-cfg` argument for each `--cfg` argument](equivalence-table-with-cfg.md).
- Open when a worked `--check-cfg` command line is needed, for Cargo-like features, several names and values, or names without values. [Checking conditional configurations: examples](examples.md).
- Open when a Cargo package gets `unexpected_cfgs` warnings and the fix belongs in `[features]`, `[lints.rust]` or `cargo::rustc-check-cfg` from a build script. [Cargo Specifics - Checking Conditional Configurations](cargo-specifics.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
