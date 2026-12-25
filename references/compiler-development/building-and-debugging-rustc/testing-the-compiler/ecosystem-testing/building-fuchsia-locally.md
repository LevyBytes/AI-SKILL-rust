# Building Fuchsia locally and modifying the checkout

Because Fuchsia uses languages other than Rust, it does not use Cargo as a build system.
It also requires the toolchain build to be configured in a [certain way](https://fuchsia.dev/fuchsia-src/development/build/rust_toolchain).

The recommended way to build Fuchsia is to use the Docker scripts that check out
and run a Fuchsia build for you.
If you've run Docker tests before,
you can simply run this command from your Rust checkout to download and build Fuchsia
using your local Rust toolchain.

```
src/ci/docker/run.sh test-x86_64-fuchsia
```

See the [Testing with Docker](../testing-with-ci/running-ci-jobs-locally-with-docker.md) chapter for more details on how to run
and debug jobs with Docker.

Note that a Fuchsia checkout is *large* – as of this writing, a checkout and
build takes over 67G of space – and as you might imagine, it takes a while to complete.

## Modifying the Fuchsia checkout

The main reason you would want to build Fuchsia locally is because you need to
investigate a regression.
After running a Docker build,
you'll find the Fuchsia checkout inside the `obj/test-x86_64-fuchsia/fuchsia` directory of your Rust
checkout.
If you modify the `KEEP_CHECKOUT` line in the [build-fuchsia.sh](https://github.com/rust-lang/rust/blob/main/src/ci/docker/host-x86_64/test-x86_64-fuchsia/build-fuchsia.sh) script to `KEEP_CHECKOUT=1`,
you can change the checkout as needed and rerun the build command above.
This will reuse all the build results from before.

You can find more options to customize the Fuchsia checkout in the [build-fuchsia.sh](https://github.com/rust-lang/rust/blob/main/src/ci/docker/host-x86_64/test-x86_64-fuchsia/build-fuchsia.sh) script.

Source: [`fuchsia`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ecosystem-test-jobs/fuchsia.md#building-fuchsia-locally).
