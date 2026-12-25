# Profiling with Sampling: collecting with Intel SEP, converting samples and using the profile

When using SEP:

```bash
sep -start -out code.tb7 -ec BR_INST_RETIRED.NEAR_TAKEN:precise=yes:pdir \
    -lbr no_filter:usr -perf-script brstack -app ./main
```

This produces a `code.perf.data.script` output which can be used with
`llvm-profgen`’s `--perfscript` input option.

3. Convert the collected profile data to LLVM’s sample profile format. This is
currently supported via the AutoFDO converter `create_llvm_prof`. Once built and
installed, you can convert the `perf.data` file to LLVM using the command:

```bash
create_llvm_prof --binary=./main --out=main.prof
```

This will read `perf.data` and the binary file `./main` and emit the profile
data in `main.prof`. Note that if you ran `perf` without the `-b` flag, you need
to use `--use_lbr=false` when calling `create_llvm_prof`.

Alternatively, the LLVM tool `llvm-profgen` can also be used to generate the
LLVM sample profile:

```bash
llvm-profgen --binary=./main --output=main.prof --perfdata=perf.data
```

Please note, `perf.data` must be collected with `-b` flag to Linux perf for the
above step to work.

When using SEP the output is in the textual format corresponding to
`llvm-profgen --perfscript`. For example:

```bash
llvm-profgen --binary=./main --output=main.prof \
    --perfscript=main.perf.data.script
```

4. Build the code again using the collected profile. This step feeds the profile
back to the optimizers. This should result in a binary that executes faster than
the original one. Note that you are not required to build the code with the
exact same arguments that you used in the first step. The only requirement is
that you build the code with the same debug info options and
`-Cprofile-sample-use`.

```bash
rustc -Cprofile-sample-use=main.prof -Zdebuginfo-for-profiling -O main.rs
```

Note that Sample-based PGO in `rustc` is mostly tested on `x86-64` Linux
platforms. It should work on other hardware architectures and operating systems
but it's not heavily tested yet.

Source: [`profile-guided-optimization`](https://doc.rust-lang.org/1.100.1/rustc/profile-guided-optimization.html#profiling-with-sampling).
