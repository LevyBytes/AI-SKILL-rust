# Exemptions in tests and constants

- Open when `dbg_macro`, `print_stdout`, `print_stderr`, `panic`, `useless_vec` or `incompatible_msrv` should skip `#[test]` and `#[cfg(test)]` code. [Test code exemptions: `dbg!`, printing, `panic!`, `vec!` and MSRV checks](debug-print-panic-vec-and-msrv-in-tests.md).
- Open when `unwrap_used` or `expect_used` is on and some calls should still pass, through `allow-unwrap-in-tests`, `allow-expect-in-consts` or `allow-unwrap-types`. [Allowing `unwrap` and `expect`: in tests, in constants and for chosen types](unwrap-and-expect.md).
- Open when deciding whether `indexing_slicing` applies to tests, and to constant code where its suggested replacement is unavailable. [`allow-indexing-slicing-in-tests` and `suppress-restriction-lint-in-const`](indexing-and-slicing.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
