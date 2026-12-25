# The `rustdoc-gui` test suite

> **FIXME**: This section is a stub. Please help us flesh it out!

This page is about the test suite named `rustdoc-gui` used to test the "GUI" of `rustdoc` (i.e., the HTML/JS/CSS as rendered in a browser).
For other rustdoc-specific test suites, see [Rustdoc test suites](../../../building-and-debugging-rustc/testing-the-compiler/compiletest/test-suites.md#rustdoc-test-suites).

These use a NodeJS-based tool called [`browser-UI-test`](https://github.com/GuillaumeGomez/browser-UI-test/) that uses [puppeteer](https://pptr.dev/) to run tests in a headless browser and check rendering and interactivity.
For information on how to write this form of test,
see [`tests/rustdoc-gui/README.md`](https://github.com/rust-lang/rust/blob/HEAD/tests/rustdoc-gui/README.md) as well as [the description of the `.goml` format](https://github.com/GuillaumeGomez/browser-UI-test/blob/main/goml-script.md).

Source: [`rustdoc-gui-test-suite`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustdoc-internals/rustdoc-gui-test-suite.md).
