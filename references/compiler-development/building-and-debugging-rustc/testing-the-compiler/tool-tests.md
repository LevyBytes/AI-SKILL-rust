# Tool tests: Cargo, Clippy, rustfmt, Miri and bootstrap

Packages that are included with Rust have all of their tests run as well.
This includes things such as cargo, clippy, rustfmt, miri, bootstrap (testing the
Rust build system itself), etc.

Most of the tools are located in the [`src/tools`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/) directory.
To run the tool's tests, just pass its path to `./x test`.

> Example: `./x test src/tools/cargo`

Usually these tools involve running `cargo test` within the tool's directory.

If you want to run only a specified set of tests, append `--test-args FILTER_NAME` to the command.

> Example: `./x test src/tools/miri --test-args padding`

In CI, some tools are allowed to fail.
Failures send notifications to the corresponding teams, and are tracked on the [toolstate website](https://rust-lang-nursery.github.io/rust-toolstate/).
More information can be found in the [toolstate documentation](https://forge.rust-lang.org/infra/toolstate.html).

Source: [`intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/intro.md#tool-tests).
