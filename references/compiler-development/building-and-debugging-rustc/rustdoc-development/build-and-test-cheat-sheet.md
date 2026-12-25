# Rustdoc cheat sheet: building, running and testing

* Run `./x setup tools` before getting started.
  This will configure `x` with nice settings for developing rustdoc and other tools, including
  downloading a copy of rustc rather than building it.
* Use `./x check rustdoc` to quickly check for compile errors.
* Use `./x build library rustdoc` to make a usable rustdoc you can run on other projects.
  * Add `library/test` to be able to use `rustdoc --test`.
  * Run `rustup toolchain link stage2 build/host/stage2` to add a
    custom toolchain called `stage2` to your rustup environment.
    After running that, `cargo +stage2 doc` in any directory will build with
    your locally-compiled rustdoc.
* Use `./x doc library` to use this rustdoc to generate the standard library docs.
  * The completed docs will be available in `build/host/doc` (under `core`, `alloc`, and `std`).
  * If you want to copy those docs to a webserver, copy all of
    `build/host/doc`, since that's where the CSS, JS, fonts, and landing page are.
  * For frontend debugging, disable the `rust.docs-minification` option in [`bootstrap.toml`](../how-to-build-and-run-the-compiler/download-rustc-and-library-tests.md).
* Use `./x test tests/rustdoc*` to run the tests using a stage1 rustdoc.
  * See [Rustdoc internals](../../high-level-compiler-architecture/rustdoc-internals/from-crate-to-clean.md) for more information about tests.
* Use `./x test tidy --extra-checks=js` to run rustdoc’s JavaScript checks (`eslint`, `es-check`, and `tsc`).

> **Note:** `./x test tidy` already runs these checks automatically when JS/TS sources changed; `--extra-checks=js` forces them explicitly.

## JavaScript CI checks

Rustdoc’s JavaScript and TypeScript are checked during CI by `eslint`, `es-check`, and `tsc` (not by compiletest).
These run as part of the `tidy` job.

```console
./x test tidy --extra-checks=js
```

The `--extra-checks=js` flag enables the frontend linting that runs in CI.

## Tests

`rustdoc`'s integration tests are split across several test suites.
See [Rustdoc tests suites](../testing-the-compiler/compiletest/test-suites.md#rustdoc-test-suites) for more details.

Source: [`rustdoc`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustdoc.md#cheat-sheet).
