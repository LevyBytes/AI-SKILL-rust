# Publishing `clippy_utils` to crates.io

## Publish `clippy_utils`

The `clippy_utils` crate is published to `crates.io` without any stability
guarantees. To do this, after the [sync](../rust-repository-sync/sync-schedule-and-purpose.md) and the release is done, switch back to
the `upstream/master` branch and publish `clippy_utils`:

> Note: The Rustup PR bumping the nightly and Clippy version **must** be merged
> before doing this.

```bash
git switch master && git pull upstream master
cargo publish --manifest-path clippy_utils/Cargo.toml
```

Source: [`release`](https://doc.rust-lang.org/1.100.1/clippy/development/infrastructure/release.html#publish-clippy_utils).
