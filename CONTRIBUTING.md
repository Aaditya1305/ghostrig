# Contributing to ghostrig

Thanks for your interest in ghostrig. Contributions of all sizes are welcome: bug reports, hardware test results, documentation, translations and code.

## Ways to contribute

- **Test on your hardware.** Run ghostrig on your PC and open an issue with your CPU, GPU, RAM, motherboard and OS, plus anything it detected incorrectly. Reports from Linux and macOS are especially useful.
- **Pick a good first issue.** Issues labelled `good first issue` are scoped to be approachable for new contributors.
- **Improve the docs.** Clearer install steps, screenshots and translations help new users a lot.
- **Suggest features.** Open an issue describing the problem you want to solve before writing a large change.

## Development setup

Requirements: Python 3.10 or newer.

```bash
git clone https://github.com/matteomarra99/ghostrig.git
cd ghostrig
pip install -e .
```

Run the CLI:

```bash
ghostrig --demo
ghostrig --target-res 1440p
ghostrig --json
```

The `--demo` mode uses a sample rig, so you can work on reporting and recommendations without specific hardware.

## Running tests

After the development setup, run these commands from the repository root:

```bash
python -m pip install pytest
python -m pytest
```

The tests use the demo profile and run offline. They fail if demo mode tries to scan your hardware.

## Project layout

- `ghostrig/cli.py` — command-line entry point and options
- `ghostrig/probes.py` — hardware detection for Windows, Linux and macOS
- `ghostrig/knowledge_base.py` — component data and upgrade knowledge
- `ghostrig/models.py` — data models
- `ghostrig/reporter.py` — terminal and JSON reporting

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Keep each pull request focused on one change.
3. Test your change with `ghostrig --demo` and, when relevant, on real hardware. Mention what you tested in the pull request description.
4. If you change detection logic, include the hardware and OS you tested on.
5. Update the README when you add or change a user-facing option.

## Privacy principle

ghostrig runs 100% locally and makes zero network requests. Please keep it that way: contributions must not add telemetry, tracking or network calls.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
