# Compiler Explorer and dist builds with Enzyme

Our compiler explorer instance can be updated to a newer rustc in a similar way.
First, prepare a docker instance.

```console
docker run -it ubuntu:22.04
export CC=clang CXX=clang++
apt update
apt install wget vim python3 git curl libssl-dev pkg-config lld ninja-build cmake clang build-essential
```

Then build rustc in a slightly altered way:

```console
git clone https://github.com/rust-lang/rust
cd rust
./configure --release-channel=nightly --enable-llvm-enzyme --enable-llvm-link-shared --enable-llvm-assertions --enable-ninja --enable-option-checking --disable-docs --set llvm.download-ci-llvm=false
./x dist
```

We then copy the tarball to our host.
The dockerid is the newest entry under `docker ps -a`.

```console
docker cp <dockerid>:/rust/build/dist/rust-nightly-x86_64-unknown-linux-gnu.tar.gz rust-nightly-x86_64-unknown-linux-gnu.tar.gz
```

Afterwards we can create a new (pre-release) tag on the EnzymeAD/rust repository and make a PR against the EnzymeAD/enzyme-explorer repository to update the tag.
Remember to ping `tgymnich` on the PR to run his update script.
Note: We should archive EnzymeAD/rust and update the instructions here.
The explorer should soon be able to get the rustc toolchain from the official rust servers.

Source: [`installation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/autodiff/installation.md#compiler-explorer-and-dist-builds).
