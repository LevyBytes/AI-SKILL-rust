# Before publishing a new crate: metadata, packaging and uploading it

Keep in mind that crate names on [crates.io](https://crates.io/) are allocated on a first-come-first-serve
basis. Once a crate name is taken, it cannot be used for another crate.

Check out the [metadata you can specify](../../cargo-reference/the-manifest-format/all-sections-and-fields.md) in `Cargo.toml` to
ensure your crate can be discovered more easily! Before publishing, make sure
you have filled out the following fields:

- [`license` or `license-file`](../../cargo-reference/the-manifest-format/license-and-license-file.md#the-license-and-license-file-fields)
- [`description`](../../cargo-reference/the-manifest-format/description-readme-keywords-and-categories.md#the-description-field)
- [`homepage`](../../cargo-reference/the-manifest-format/documentation-homepage-and-repository.md#the-homepage-field)
- [`repository`](../../cargo-reference/the-manifest-format/documentation-homepage-and-repository.md#the-repository-field)
- [`readme`](../../cargo-reference/the-manifest-format/description-readme-keywords-and-categories.md#the-readme-field)

It would also be a good idea to include some [`keywords`](../../cargo-reference/the-manifest-format/description-readme-keywords-and-categories.md#the-keywords-field) and [`categories`](../../cargo-reference/the-manifest-format/description-readme-keywords-and-categories.md#the-categories-field),
though they are not required.

If you are publishing a library, you may also want to consult the [Rust API
Guidelines](https://rust-lang.github.io/api-guidelines/).

## Packaging a crate

The next step is to package up your crate and upload it to [crates.io](https://crates.io/). For
this we’ll use the [`cargo publish`](../../cargo-commands/publishing-commands/cargo-publish/cargo-publish-description.md) subcommand. This command performs the following
steps:

1. Perform some verification checks on your package.
2. Compress your source code into a `.crate` file.
3. Extract the `.crate` file into a temporary directory and verify that it
   compiles.
4. Upload the `.crate` file to [crates.io](https://crates.io/).
5. The registry will perform some additional checks on the uploaded package
   before adding it.

It is recommended that you first run `cargo publish --dry-run` (or [`cargo package`](../../cargo-commands/publishing-commands/cargo-package/cargo-package-description.md) which is equivalent) to ensure there aren't any warnings or errors
before publishing. This will perform the first three steps listed above.

```console
$ cargo publish --dry-run
```

You can inspect the generated `.crate` file in the `target/package` directory.
[crates.io](https://crates.io/) currently has a 10MB size limit on the `.crate` file. You may want
to check the size of the `.crate` file to ensure you didn't accidentally
package up large assets that are not required to build your package, such as
test data, website documentation, or code generation. You can check which
files are included with the following command:

```console
$ cargo package --list
```

Cargo will automatically ignore files ignored by your version control system
when packaging, but if you want to specify an extra set of files to ignore you
can use the [`exclude` key](../../cargo-reference/the-manifest-format/exclude-and-include.md) in the
manifest:

```toml
[package]
# ...
exclude = [
    "public/assets/*",
    "videos/*",
]
```

If you’d rather explicitly list the files to include, Cargo also supports an
[`include` key](../../cargo-reference/the-manifest-format/exclude-and-include.md), which if set, overrides the `exclude` key:

```toml
[package]
# ...
include = [
    "**/*.rs",
]
```

## Uploading the crate

When you are ready to publish, use the [`cargo publish`](../../cargo-commands/publishing-commands/cargo-publish/cargo-publish-description.md) command
to upload to [crates.io](https://crates.io/):

```console
$ cargo publish
```

And that’s it, you’ve now published your first crate!

Source: [`publishing`](https://doc.rust-lang.org/1.100.1/cargo/reference/publishing.html#before-publishing-a-new-crate).
