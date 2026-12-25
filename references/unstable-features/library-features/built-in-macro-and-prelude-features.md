# Unstable library features: built-in macros and preludes

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `cfg_accessible` | `macros::builtin::cfg_accessible` | [#64797](https://github.com/rust-lang/rust/issues/64797) |
| `cfg_eval` | `macros::builtin::cfg_eval` | [#82679](https://github.com/rust-lang/rust/issues/82679) |
| `concat_bytes` | `concat_bytes` | [#87555](https://github.com/rust-lang/rust/issues/87555) |
| `derive_const` | `macros::builtin::derive_const` | [#118304](https://github.com/rust-lang/rust/issues/118304) |
| `derive_macro_global_path` | no public item | [#154645](https://github.com/rust-lang/rust/issues/154645) |
| `log_syntax` | `log_syntax` | [#29598](https://github.com/rust-lang/rust/issues/29598) |
| `prelude_future` | no public item | none |
| `prelude_next` | no public item | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
