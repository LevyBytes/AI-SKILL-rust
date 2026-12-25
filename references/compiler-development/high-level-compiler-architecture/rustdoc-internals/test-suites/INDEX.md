# Rustdoc test suites

- Open when writing a first test of generated HTML with `PATH`, `XPATH` and `PATTERN` arguments or documented auxiliary crates. [The `rustdoc-html` test suite: HtmlDocCk and compiletest directives](rustdoc-html-directives.md).
- Open when looking up the arguments of one assertion about a generated page. [HtmlDocCk checks: `has`, `hasraw`, `matches`, `matchesraw`, `count`, `snapshot`, `has-dir` and `files`](htmldocck-checks.md).
- Open when a negated check may pass for the wrong reason, or an XPath expression is not supported. [The `rustdoc-html` test suite: caveats and limitations](rustdoc-html-caveats-and-limitations.md).
- Open when a search query and its expected results should be written as a `.js` file run by NodeJS. [Testing the search engine with `rustdoc-js` and `rustdoc-js-std`](rustdoc-js-search-tests.md).
- Open when rendering or interaction in a headless browser should be tested with a `.goml` file. [The `rustdoc-gui` test suite](rustdoc-gui.md).
- Open when asserting values in the JSON output with `//@ is`, `//@ has` or similar directives. [The `rustdoc-json` test suite: jsondoclint and jsondocck](rustdoc-json.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
