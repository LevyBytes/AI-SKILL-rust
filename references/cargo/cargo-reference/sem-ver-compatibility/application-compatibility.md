# Application compatibility: versions of binaries

Cargo projects may also include executable binaries which have their own
interfaces (such as a CLI interface, OS-level interaction, etc.). Since these
are part of the Cargo package, they often use and share the same version as
the package. You will need to decide if and how you want to employ a SemVer
contract with your users in the changes you make to your application. The
potential breaking and compatible changes to an application are too numerous
to list, so you are encouraged to use the spirit of the [SemVer](https://semver.org/) spec to guide
your decisions on how to apply versioning to your application, or at least
document what your commitments are.

Source: [`semver`](https://doc.rust-lang.org/1.100.1/cargo/reference/semver.html#application-compatibility).
