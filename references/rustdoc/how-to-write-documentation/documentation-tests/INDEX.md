# Documentation tests

- Open when a code block in `///` comments should be checked by `rustdoc --test`, or a text block is run by mistake. [Writing a documentation test, and when it passes](writing-a-doctest.md).
- Open when asking why an example compiles without `main`, or which code is added before it. [How rustdoc wraps an example: `fn main`, `extern crate` and `allow`](pre-processing-examples.md).
- Open when an example needs imports or a wrapper function to compile and readers should not see them. [Hiding setup code with `#`](hiding-setup-lines.md).
- Open when text and code alternate and each block still has to be tested as a whole. [Explaining a program over several blocks with repeated hidden lines](explaining-code-in-several-blocks.md).
- Open when an example with error propagation fails with mismatched types. [Using `?` in doc tests](question-mark-in-doctests.md).
- Open when an example compiles but its warnings are hidden, including `unused` ones. [Showing compiler warnings from doctests](showing-warnings.md).
- Open when an example calls an exported `macro_rules!` macro and needs `#[macro_use] extern crate`. [Doctests for macros](documenting-macros.md).
- Open when an example must not run, must panic or must be rejected by the compiler. [Code block attributes: `ignore`, `should_panic`, `no_run` and `compile_fail`](ignore-no-run-should-panic-and-compile-fail.md).
- Open when one example needs different language rules than the rest of the crate. [`edition2015` to `edition2024` on a code block](edition-attributes.md).
- Open when examples depend on their location or process and break since doctests are combined in the 2024 edition. [`standalone_crate`: keeping a doctest out of the merged binary](standalone-crate.md).
- Open when an example only fails on one operating system or architecture. [`ignore-x86_64` and similar: skipping a doctest on some targets](ignore-target-attributes.md).
- Open when a block holds another language and a highlighter should recognize it. [`custom` and `{class=...}`: CSS classes on code blocks](custom-css-classes.md).
- Open when an example shows unit tests and they should be executed in place of `main`. [`test_harness`: running `#[test]` functions in a doctest](test-harness.md).
- Open when comparing fenced with indented blocks, or adding tests such as a README's examples without showing them in the docs. [Code block syntax, and items that exist only under `cfg(doctest)`](syntax-reference-and-cfg-doctest.md).
- Open when an example reads a file by relative path, or `file!()` and diagnostics show the wrong folder in a workspace. [Compilation and run directories of doctests](compilation-and-run-directories.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
