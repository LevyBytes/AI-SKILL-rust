# What is bootstrap? Running it with `./x`, `x.py` or the `x` tool

Bootstrap is the build tool for the `rust` repository.
It can build docs, run tests, and build the compiler and standard library.

This chapter focuses on the basics to be productive, but
if you want to learn more about bootstrap, [read this chapter](../../bootstrapping/why-rust-compiles-itself.md).

## Running bootstrap

Bootstrap can be run on most systems (Unix, Windows if configured) in this way:

```sh
./x <subcommand> [flags]
```

This is how the documentation and examples assume you are running bootstrap.
Some alternative ways are:

```sh
# In Windows PowerShell (if PowerShell is configured to run scripts)
./x <subcommand> [flags]
# In NuShell (if PowerShell is configured to run scripts). `./x` does not work in NuShell if `.py` files are not configured to run Python.
./x.ps1 <subcommand> [flags]

# On the Windows Command Prompt (if .py files are configured to run Python)
x.py <subcommand> [flags]

# You can also run Python yourself, e.g.:
python x.py <subcommand> [flags]

# On a Unix shell if you have `python3` but an `sh` that doesn't support `local`, e.g. on Solaris
./x.py <subcommand> [flags]
```

On Windows, the PowerShell commands may give you an error that looks like this:

```
PS C:\Users\vboxuser\rust> ./x
./x : File C:\Users\vboxuser\rust\x.ps1 cannot be loaded because running scripts is disabled on this system. For more
information, see about_Execution_Policies at https://go.microsoft.com/fwlink/?LinkID=135170.
At line:1 char:1
+ ./x
+ ~~~
    + CategoryInfo          : SecurityError: (:) [], PSSecurityException
    + FullyQualifiedErrorId : UnauthorizedAccess
```

You can avoid this error by allowing PowerShell to run local scripts:

```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Running bootstrap slightly more conveniently

There is a binary that wraps bootstrap called `x`.
It runs `./x`, and can be installed system-wide and run from any subdirectory of a checkout.
It also looks up the appropriate version of Python to use and avoids depending on which shell you're currently using.

You can install it with `cargo install --locked --path src/tools/x`.

Source: [`how-to-build-and-run`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/how-to-build-and-run.md#what-is-bootstrap).
