# Profiling with Sampling: building with line tables and collecting samples with Linux `perf`

Sampling profilers are used to collect runtime information, such as hardware
counters, while your application executes. They are typically very efficient and
do not incur a large runtime overhead. The sample data collected by the profiler
can be used during compilation to determine what the most executed areas of the
code are.

Using the data from a sample profiler requires some changes in the way a program
is built. Before the compiler can use profiling information, the code needs to
execute under the profiler. The following is the usual build cycle when using
sample profilers for optimization:

1. Build the code with source line table information. You can use all the usual
build flags that you always build your application with. The only requirement is
that DWARF debug info including source line information is generated. This DWARF
information is important for the profiler to be able to map instructions back to
source line locations. The accuracy of this DWARF information can be improved
with the (unstable) `-Zdebuginfo-for-profiling` option. For example:

```bash
rustc -Cdebuginfo=line-tables-only -Zdebuginfo-for-profiling -O main.rs
```

Additionally emitted by `debuginfo-for-profiling` information helps the
compiler distinguish different basic blocks during the optimization even
if they have the same source line location, that consequently improves
the accuracy of the profile-guided optimization.

2. Run the executable under a sampling profiler. The specific profiler you use
does not really matter, as long as its output can be converted into the format
that the LLVM optimizer understands.

Two such profilers are the Linux Perf [profiler](https://perf.wiki.kernel.org/)
and Intel’s Sampling Enabling Product (SEP), available as part of Intel VTune.
While Perf is Linux-specific, SEP can be used on Linux, Windows, and FreeBSD.

The LLVM tool `llvm-profgen` can convert output of either Perf or SEP. An
external project, [AutoFDO](https://github.com/google/autofdo), also provides a
`create_llvm_prof` tool which supports Linux Perf output.

When using Perf:

```bash
perf record -b -e BR_INST_RETIRED.NEAR_TAKEN:uppp ./main
```

If the event above is unavailable, `branches:u` is probably next-best.

Note the use of the `-b` flag. This tells Perf to use the Last Branch Record
(LBR) to record call chains. While this is not strictly required, it provides
better call information, which improves the accuracy of the profile data.

Source: [`profile-guided-optimization`](https://doc.rust-lang.org/1.100.1/rustc/profile-guided-optimization.html#profiling-with-sampling).
