# Unstable library features: strings, characters and byte strings

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `ascii_char` | `ascii::ascii_char::AsciiChar::make_uppercase`, `AsciiChar::is_punctuation`, `AsciiChar::from_u8` and 52 more | [#110998](https://github.com/rust-lang/rust/issues/110998) |
| `ascii_char_variants` | no public item | [#110998](https://github.com/rust-lang/rust/issues/110998) |
| `bstr` | `bstr`, `RangeInclusive::get_unchecked_mut`, `RangeToInclusive::get_unchecked` and 125 more | [#134915](https://github.com/rust-lang/rust/issues/134915) |
| `bstr_internals` | no public item | none |
| `bstr_to_string` | `ByteStr::fmt`, `ByteString::fmt`, `ByteString::to_string` | [#134915](https://github.com/rust-lang/rust/issues/134915) |
| `case_ignorable` | `char::is_case_ignorable` | [#154848](https://github.com/rust-lang/rust/issues/154848) |
| `casefold` | `char::to_casefold_unnormalized`, `ToCasefold::fmt`, `ToCasefold::advance_back_by` and 14 more | [#157000](https://github.com/rust-lang/rust/issues/157000) |
| `char_internals` | no public item | none |
| `char_to_u32` | `char::to_u32` | [#158938](https://github.com/rust-lang/rust/issues/158938) |
| `char_unassigned_private_use` | `char::is_assigned`, `char::is_private_use` | [#158322](https://github.com/rust-lang/rust/issues/158322) |
| `default_ignorable` | `char::is_default_ignorable` | [#160583](https://github.com/rust-lang/rust/issues/160583) |
| `is_ascii_octdigit` | `char::is_ascii_octdigit`, `u8::is_ascii_octdigit` | [#101288](https://github.com/rust-lang/rust/issues/101288) |
| `pattern` | `Pattern::is_suffix_of`, `char::strip_suffix_of`, `CharSearcher::next_match` and 140 more | [#27721](https://github.com/rust-lang/rust/issues/27721) |
| `str_as_str` | `str::as_str`, `[T]::as_slice`, `CStr::as_c_str` and 3 more | [#130366](https://github.com/rust-lang/rust/issues/130366) |
| `str_copy_from_str` | `str::copy_from_str` | [#159841](https://github.com/rust-lang/rust/issues/159841) |
| `str_from_raw_parts` | `str::converts::from_raw_parts`, `str::converts::from_raw_parts_mut` | [#119206](https://github.com/rust-lang/rust/issues/119206) |
| `str_internals` | `str::validations::utf8_char_width`, `str::validations::next_code_point`, `str::lossy::Debug` | none |
| `str_lines_remainder` | `Lines::remainder` | [#77998](https://github.com/rust-lang/rust/issues/77998) |
| `str_split_inclusive_remainder` | `SplitInclusive::remainder` | [#77998](https://github.com/rust-lang/rust/issues/77998) |
| `str_split_remainder` | `Split::remainder`, `RSplitN::remainder`, `RSplitTerminator::remainder` and 3 more | [#77998](https://github.com/rust-lang/rust/issues/77998) |
| `str_split_whitespace_remainder` | `SplitWhitespace::remainder`, `SplitAsciiWhitespace::remainder` | [#77998](https://github.com/rust-lang/rust/issues/77998) |
| `string_into_chars` | `string::String::into_chars`, `IntoChars::Item`, `IntoChars::size_hint` and 9 more | [#133125](https://github.com/rust-lang/rust/issues/133125) |
| `string_remove_matches` | `String::remove_matches` | [#72826](https://github.com/rust-lang/rust/issues/72826) |
| `string_replace_in_place` | `String::replace_first`, `String::replace_last` | [#147949](https://github.com/rust-lang/rust/issues/147949) |
| `titlecase` | `ToTitlecase::clone`, `CharCase::cmp`, `CharCase::clone` and 23 more | [#153892](https://github.com/rust-lang/rust/issues/153892) |
| `u8_split_ascii_whitespace` | `SplitAsciiWhitespace::last`, `SplitAsciiWhitespace::next`, `SplitAsciiWhitespace::fmt` and 7 more | [#147878](https://github.com/rust-lang/rust/issues/147878) |
| `unicode_internals` | no public item | none |
| `utf16_extra` | `u16::is_utf16_surrogate` | [#94919](https://github.com/rust-lang/rust/issues/94919) |
| `wtf8_internals` | no public item | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
