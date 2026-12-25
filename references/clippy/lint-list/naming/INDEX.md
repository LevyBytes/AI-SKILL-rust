# Names of variables, types, fields and modules

- Open when Clippy reports `clippy::module_name_repetitions`, which flags public item names that are prefixed or suffixed by the containing public module's name. [`clippy::module_name_repetitions` (restriction)](module-name-repetitions-lint.md).
- Open when Clippy reports `clippy::enum_variant_names`, which flags enum variants that share a prefix or suffix. [`clippy::enum_variant_names` (style)](enum-variant-names-lint.md).
- Open when Clippy reports `clippy::struct_field_names`, which flags struct fields that repeat a common prefix or suffix or the name of the struct. [`clippy::struct_field_names` (pedantic)](struct-field-names-lint.md).
- Open when Clippy reports `clippy::upper_case_acronyms`, which flags names in capitals only and, if configured, names with a capitalized acronym such as `HTTPResponse`. [`clippy::upper_case_acronyms` (style)](upper-case-acronyms-lint.md).
- Open when Clippy reports `clippy::similar_names`, which flags names that differ in only one character. [`clippy::similar_names` (pedantic)](similar-names-lint.md).
- Open when Clippy reports `clippy::many_single_char_names`, which flags a function with too many variables whose names are one character long. [`clippy::many_single_char_names` (pedantic)](many-single-char-names-lint.md).
- Open when Clippy reports `clippy::min_ident_chars`, which flags identifiers shorter than the configured number of characters. [`clippy::min_ident_chars` (restriction)](min-ident-chars-lint.md).
- Open when Clippy reports `clippy::disallowed_names`, which flags variables with a disallowed name such as `foo`. [`clippy::disallowed_names` (style)](disallowed-names-lint.md).
- Open when Clippy reports `clippy::disallowed_script_idents`, which flags identifiers written in a Unicode script that the configuration does not allow. [`clippy::disallowed_script_idents` (restriction)](disallowed-script-idents-lint.md).
- Open when Clippy reports `clippy::used_underscore_binding`, which flags bindings with a single leading underscore. [`clippy::used_underscore_binding` (pedantic)](used-underscore-binding-lint.md).
- Open when Clippy reports `clippy::used_underscore_items`, which flags the use of a function, struct or other item whose name starts with one underscore. [`clippy::used_underscore_items` (pedantic)](used-underscore-items-lint.md).
- Open when Clippy reports `clippy::just_underscores_and_digits`, which flags variables whose name consists only of underscores and digits. [`clippy::just_underscores_and_digits` (style)](just-underscores-and-digits-lint.md).
- Open when Clippy reports `clippy::duplicate_underscore_argument`, which flags function arguments whose names differ only by a leading underscore. [`clippy::duplicate_underscore_argument` (style)](duplicate-underscore-argument-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
