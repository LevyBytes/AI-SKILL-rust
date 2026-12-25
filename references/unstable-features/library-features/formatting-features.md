# Unstable library features: formatting

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `const_format_args` | `const_format_args` | none |
| `debug_closure_helpers` | `DebugSet::entry_with`, `DebugStruct::field_with`, `DebugTuple::field_with` and 3 more | [#117729](https://github.com/rust-lang/rust/issues/117729) |
| `flt2dec` | no public item | none |
| `fmt_arguments_from_str` | `Arguments::from_str` | [#148905](https://github.com/rust-lang/rust/issues/148905) |
| `fmt_helpers_for_derive` | no public item | none |
| `fmt_internals` | `NumBufferTrait::Buf`, `fmt::num_buffer::NumBufferTrait`, `fmt::rt::Argument` and 1 more | none |
| `format_args_nl` | no public item | none |
| `formatting_options` | `FormattingOptions::get_sign`, `DebugAsHex::eq`, `FormattingOptions::sign_aware_zero_pad` and 32 more | [#118117](https://github.com/rust-lang/rust/issues/118117) |
| `numfmt` | no public item | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
