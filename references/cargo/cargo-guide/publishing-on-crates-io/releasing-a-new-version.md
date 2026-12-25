# Publishing a new version of an existing crate

In order to release a new version, change [the `version` value](../../cargo-reference/the-manifest-format/name-version-and-authors.md#the-version-field) specified in your `Cargo.toml` manifest.
Keep in mind [the SemVer rules](../../cargo-reference/sem-ver-compatibility/how-to-read-this-guide.md) which provide guidelines on what is a compatible change.
Then run [`cargo publish`](../../cargo-commands/publishing-commands/cargo-publish/cargo-publish-description.md) as described above to upload the new version.

> [!TIP]
> Consider the full release process and automate what you can.
>
> Each version should include:
> - A changelog entry, preferably [manually curated](https://keepachangelog.com/en/1.0.0/) though a generated one is better than nothing
> - A [git tag](https://git-scm.com/book/en/v2/Git-Basics-Tagging) pointing to the published commit
>
> Examples of third-party tools that are representative of different workflows include (in alphabetical order):
> - [cargo-release](https://crates.io/crates/cargo-release)
> - [cargo-smart-release](https://crates.io/crates/cargo-smart-release)
> - [release-plz](https://crates.io/crates/release-plz)
>
> For more, see [crates.io](https://crates.io/search?q=cargo%20release).

Source: [`publishing`](https://doc.rust-lang.org/1.100.1/cargo/reference/publishing.html#publishing-a-new-version-of-an-existing-crate).
