# Fuchsia integration tests: CI job, contacts and target support

[Fuchsia](https://fuchsia.dev) is an open-source operating system with about 2
million lines of Rust code.[^loc] It has caught a large number of [regressions](https://gist.github.com/tmandry/7103eba4bd6a6fb0c439b5a90ae355fa)
in the past and was subsequently included in CI.

## What to do if the Fuchsia job breaks?

Please contact the [fuchsia](../../../contributing-to-rust/notification-groups/operating-system-groups-windows-apple-and-linux.md) ping group and ask them for help.

```text
@rustbot ping fuchsia
```

## Building Fuchsia in CI

Fuchsia builds as part of the suite of bors tests that run before a pull request is merged.

If you are worried that a pull request might break the Fuchsia builder and want
to test it out before submitting it to the bors queue,
simply ask bors to run the try job that builds the Fuchsia integration:

```text
@bors try jobs=test-x86_64-fuchsia
```

## Fuchsia target support

To learn more about Fuchsia target support,
see the Fuchsia chapter in [the rustc book](../../../../compiler/platform-support/bsd-and-unix/fuchsia/maintainers-and-requirements.md).

[^loc]: As of June 2024, Fuchsia had about 2 million lines of first-party Rust code and a roughly equal amount of third-party code, as counted by tokei (excluding comments and blanks).

Source: [`fuchsia`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ecosystem-test-jobs/fuchsia.md).
