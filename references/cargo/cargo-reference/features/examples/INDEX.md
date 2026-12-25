# Features examples from published crates

- Open when a flag should leave out rarely used code, as in `syn` and `winapi`, or change behavior, as `preserve_order` does in `serde_json`. [Features examples: minimizing build times and file sizes, and extending behavior](smaller-builds-and-extended-behavior.md).
- Open when a library should work with and without the standard library. [`no_std` support through a `std` feature](no-std-support.md).
- Open when users should control a helper crate through yours, as `regex` does for `regex-syntax` and `serde` for its derive macros. [Re-exporting dependency features and a proc-macro companion package](re-exporting-features-and-proc-macros.md).
- Open when users should choose between the installed system library and one built from source, as `openssl` does with `vendored`. [Vendoring of C libraries behind a feature](vendored-c-libraries.md).
- Open when several enabled flags conflict and one should win, as the maximum log levels do in `log`. [Feature precedence for mutually exclusive features](feature-precedence.md).
- Open when an API needs the nightly compiler or may still change, and users should opt in to it. [Nightly-only features and experimental features](nightly-only-and-experimental.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
