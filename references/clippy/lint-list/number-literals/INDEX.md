# How number literals are written

- Open when Clippy reports `clippy::unreadable_literal`, which flags long number literals without underscores. [`clippy::unreadable_literal` (pedantic)](unreadable-literal-lint.md).
- Open when Clippy reports `clippy::inconsistent_digit_grouping`, which flags number literals whose underscores group the digits unevenly. [`clippy::inconsistent_digit_grouping` (style)](inconsistent-digit-grouping-lint.md).
- Open when Clippy reports `clippy::large_digit_groups`, which flags number literals whose underscores leave groups with too many digits. [`clippy::large_digit_groups` (pedantic)](large-digit-groups-lint.md).
- Open when Clippy reports `clippy::unusual_byte_groupings`, which flags hexadecimal and binary literals whose underscores do not separate nibbles or bytes. [`clippy::unusual_byte_groupings` (style)](unusual-byte-groupings-lint.md).
- Open when Clippy reports `clippy::mistyped_literal_suffixes`, which flags number literals such as `2_32` whose digits look like a mistyped type suffix. [`clippy::mistyped_literal_suffixes` (correctness)](mistyped-literal-suffixes-lint.md).
- Open when Clippy reports `clippy::unseparated_literal_suffix`, which flags number literals such as `123832i32` without an underscore before the suffix. [`clippy::unseparated_literal_suffix` (restriction)](unseparated-literal-suffix-lint.md).
- Open when Clippy reports `clippy::separated_literal_suffix`, which flags number literals such as `123832_i32` with an underscore before the suffix. [`clippy::separated_literal_suffix` (restriction)](separated-literal-suffix-lint.md).
- Open when Clippy reports `clippy::mixed_case_hex_literals`, which flags hexadecimal literals that mix upper and lower case digits. [`clippy::mixed_case_hex_literals` (style)](mixed-case-hex-literals-lint.md).
- Open when Clippy reports `clippy::decimal_literal_representation`, which flags decimal literals that would be clearer in hexadecimal. [`clippy::decimal_literal_representation` (restriction)](decimal-literal-representation-lint.md).
- Open when Clippy reports `clippy::zero_prefixed_literal`, which flags integer literals that start with `0`, which are decimal and not octal. [`clippy::zero_prefixed_literal` (complexity)](zero-prefixed-literal-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
