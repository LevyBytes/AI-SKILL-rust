# Analyzing a perf profile with `perf focus`: time spent in a function

Once you've gathered a perf profile, we want to get some information about it.
For this, I personally use [perf focus](https://github.com/nikomatsakis/perf-focus).
It's a kind of simple but useful tool that lets you answer queries like:

- "how much time was spent in function F" (no matter where it was called from)
- "how much time was spent in function F when it was called from G"
- "how much time was spent in function F *excluding* time spent in G"
- "what functions does F call and how much time does it spend in them"

To understand how it works, you have to know just a bit about perf.
Basically, perf works by *sampling* your process on a regular basis (or whenever some event occurs).
For each sample, perf gathers a backtrace.
`perf focus` lets you write a regular expression that tests
which functions appear in that backtrace, and then tells you which
percentage of samples had a backtrace that met the regular expression.
It's probably easiest to explain by walking through how I would analyze NLL performance.

## Installing `perf-focus`

You can install perf-focus using `cargo install`:

```bash
cargo install --locked perf-focus
```

## Example: How much time is spent in MIR borrowck?

Let's say we've gathered the NLL data for a test.
We'd like to know how much time it is spending in the MIR borrow-checker.
The "main" function of the MIR borrowck is called `do_mir_borrowck`, so we can do
this command:

```bash
$ perf focus '{do_mir_borrowck}'
Matcher    : {do_mir_borrowck}
Matches    : 228
Not Matches: 542
Percentage : 29%
```

The `'{do_mir_borrowck}'` argument is called the **matcher**. It
specifies the test to be applied on the backtrace.
In this case, the `{X}` indicates that there must be *some* function on the backtrace
that meets the regular expression `X`.
In this case, that regex is just the name of the function we want
(in fact, it's a subset of the name;
the full name includes a bunch of other stuff, like the module path).
In this mode, perf-focus just prints out the percentage of
samples where `do_mir_borrowck` was on the stack: in this case, 29%.

**A note about c++filt.** To get the data from `perf`, `perf focus`
  currently executes `perf script` (perhaps there is a better way...).
  I've sometimes found that `perf script` outputs C++ mangled
  names. This is annoying. You can tell by running `perf script | head` yourself - if you see names like `5rustc6middle` instead of
  `rustc::middle`, then you have the same problem.
  You can solve this by doing:

```bash
perf script | c++filt | perf focus --from-stdin ...
```

This will pipe the output from `perf script` through `c++filt` and
should mostly convert those names into a more friendly format.
The `--from-stdin` flag to `perf focus` tells it to get its data from
stdin, rather than executing `perf focus`.
We should make this more convenient (at worst, maybe add a `c++filt` option to `perf focus`, or
just always use it - it's pretty harmless).

## Example: How much time does MIR borrowck spend solving traits?

Perhaps we'd like to know how much time MIR borrowck spends in the trait checker.
We can ask this using a more complex regex:

```bash
$ perf focus '{do_mir_borrowck}..{^rustc::traits}'
Matcher    : {do_mir_borrowck},..{^rustc::traits}
Matches    : 12
Not Matches: 1311
Percentage : 0%
```

Here we used the `..` operator to ask "how often do we have
`do_mir_borrowck` on the stack and then, later, some function whose
name begins with `rustc::traits`?" (basically, code in that module).
It turns out the answer is "almost never" - only 12 samples fit that
description (if you ever see *no* samples, that often indicates your query is messed up).

If you're curious, you can find out exactly which samples by using the `--print-match` option.
This will print out the full backtrace for each sample.
The `|` at the front of the line indicates the part that the regular expression matched.

Source: [`with-perf`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/profiling/with-perf.md#analyzing-a-perf-profile-with-perf-focus).
