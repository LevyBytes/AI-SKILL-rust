# `-Z prerelease`: selecting a pre-release with `cargo update --precise`

* Tracking Issue: [#13290](https://github.com/rust-lang/cargo/issues/13290)
* RFC: [#3493](https://github.com/rust-lang/rfcs/pull/3493)

The `-Zprerelease` flag allows pre-release versions to be selected with `update --precise`
even when a pre-release is not specified by a projects `Cargo.toml`.

Take for example this `Cargo.toml`.

```toml
[dependencies]
my-dependency = "0.1.1"
```

It's possible to update `my-dependency` to a pre-release with `update -Zprerelease my-dependency --precise 0.1.2-pre.0`.
This is because `0.1.2-pre.0` is considered compatible with `0.1.1`.
It would not be possible to upgrade to `0.2.0-pre.0` from `0.1.1` in the same way.
Subsequent `cargo` commands must also pass `-Zprerelease` to keep the locked pre-release.
Without the flag, Cargo considers `0.1.2-pre.0` incompatible with `0.1.1` again
and may either downgrade `my-dependency` back to `0.1.1` or fail with a resolution error.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#prerelease).
