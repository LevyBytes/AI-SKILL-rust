# `cargo doc`: documentation options `--open`, `--no-deps` and `--document-private-items`

**`--open`**

Open the docs in a browser after building them. This will use your default
browser unless you define another one in the `BROWSER` environment variable
or use the [`doc.browser`](../../../cargo-reference/configuration/doc-browser.md#docbrowser) configuration
option.

**`--no-deps`**

Do not build documentation for dependencies.

**`--document-private-items`**

Include non-public items in the documentation. This will be enabled by default if documenting a binary target.

Source: [`cargo-doc`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-doc.html#documentation-options).
