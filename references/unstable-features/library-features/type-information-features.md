# Unstable library features: type information, discriminants and pattern types

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `const_type_name` | no public item | [#63084](https://github.com/rust-lang/rust/issues/63084) |
| `discriminant_kind` | `DiscriminantKind::Discriminant`, `marker::DiscriminantKind` | none |
| `pattern_type_macro` | `i16::sub_one`, `i128::sub_one`, `u16::sub_one` and 38 more | [#123646](https://github.com/rust-lang/rust/issues/123646) |
| `pattern_type_range_trait` | `pat::RangePattern`, `RangePattern::MAX`, `RangePattern::sub_one` and 1 more | [#123646](https://github.com/rust-lang/rust/issues/123646) |
| `sized_type_properties` | no public item | none |
| `type_ascription` | `macros::builtin::type_ascribe` | [#23416](https://github.com/rust-lang/rust/issues/23416) |
| `type_info` | `FieldId::partial_cmp`, `TypeKind::fmt`, `Generic::fmt` and 72 more | [#146922](https://github.com/rust-lang/rust/issues/146922) |
| `variant_count` | `mem::variant_count` | [#73662](https://github.com/rust-lang/rust/issues/73662) |
| `view_type_macro` | `view_type`, `view` | [#155938](https://github.com/rust-lang/rust/issues/155938) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
