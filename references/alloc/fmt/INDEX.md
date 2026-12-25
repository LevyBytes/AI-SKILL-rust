# `std::fmt` module: format strings

- Open when values are turned into text for the first time, or a format string held in a variable is rejected by the compiler. [`std::fmt`: the module and basic use of `format!`](module-and-basic-usage.md).
- Open when writing `{}` and `{0}` with repeated, reordered or mixed arguments. [`std::fmt`: positional parameters](positional-parameters.md).
- Open when writing `{name}` in a format string, with `name = value` arguments or variables in scope. [`std::fmt`: named parameters and captured variables](named-parameters.md).
- Open when output needs columns, padding or centering, such as `{:5}`, `{:-<5}`, `{:^5}` or `{:width$}`. [`std::fmt`: formatting parameters after the colon, width, fill and alignment](width-fill-and-alignment.md).
- Open when a number needs its sign, a `0x` prefix or leading zeros, or `{:#?}` should pretty-print. [`std::fmt`: the flags `+`, `#` and `0`](sign-alternate-form-and-zero-padding.md).
- Open when rounding a float to a number of decimals, or cutting a string to a maximum width. [`std::fmt`: precision with `.N`, `.N$` and `.*`](precision.md).
- Open when a decimal separator or number format should follow the user's locale. [`std::fmt`: no localization](localization.md).
- Open when output must contain a literal brace, written as `{{` or `}}`. [`std::fmt`: escaping `{` and `}`](escaping-braces.md).
- Open when the exact order and form of argument, fill, sign, width, precision and type in a format specifier is in question. [`std::fmt`: the grammar of format strings](format-string-grammar.md).
- Open when choosing between `{}`, `{:?}`, `{:x}` or `{:e}`, or writing `fmt` for a type of your own. [`std::fmt`: formatting traits and implementing `Display` or `Debug`](formatting-traits.md).
- Open when formatted text should go to a stream, stdout or stderr without building a `String` first. [`std::fmt`: `write!`, `print!`, `eprint!` and `format_args!`](related-macros.md).
- Open when an `Arguments` value from `format_args!` should become a `String`. [`std::fmt::format` function](format-function.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
