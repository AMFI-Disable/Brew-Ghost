<div align="center">

# Brew-Ghost

**Exorcise The Freeloaders In Your Homebrew Cellar**  
*Behavioral shell-history analyzer that safely identifies and purges abandoned packages idle for over 90 days.*

[![Website: Live](https://img.shields.io/badge/Website-Live-FBC02D.svg?style=flat-square)](https://amfi-disable.github.io/Brew-Ghost/)
[![Platform: macOS & Linux](https://img.shields.io/badge/Platform-macOS%20%7C%20Linux-blue.svg?style=flat-square&logo=apple)](https://apple.com)
[![Zsh](https://img.shields.io/badge/Shell-Zsh-orange.svg?style=flat-square)](https://www.zsh.org/)
[![Tap: AMFI-Disable/tap](https://img.shields.io/badge/Tap-AMFI--Disable%2Ftap-blue.svg?style=flat-square&logo=homebrew)](https://brew.sh)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](license)
[![Privacy: Zero Telemetry](https://img.shields.io/badge/Privacy-Zero%20Telemetry%20%2F%20100%25%20Local-purple.svg?style=flat-square)](#how-it-works)

[中文文档](readme.zh-cn.md) · [Contributing](contributing.md) · [Changelog](changelog.md) · [Security Policy](security.md) · [MIT License](license)

</div>

---

## Star History

<a href="https://www.star-history.com/?type=date&repos=amfi-disable%2Fbrew-ghost">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=amfi-disable%2Fbrew-ghost&type=date&theme=dark&legend=top-left" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=amfi-disable%2Fbrew-ghost&type=date&legend=top-left" />
    <img alt="AMFI-Disable/Brew-Ghost Star History Chart" src="https://api.star-history.com/chart?repos=amfi-disable%2Fbrew-ghost&type=date&legend=top-left" />
  </picture>
</a>

---

## Installation

Install `Brew-Ghost` using the official Homebrew Tap:

```bash
# 1. Tap the repository
brew tap AMFI-Disable/tap

# 2. Install Brew-Ghost
brew install AMFI-Disable/tap/brew-ghost
```

---

## Usage

Once installed, you can scan your Cellar by running:

```bash
# Scan and identify ghost packages (read-only mode)
brew-ghost
```

### Exorcising Ghosts (Cleanup)

To safely purge the identified ghosts, use the `--exorcise` flag:

```bash
# Purge packages idle for more than 90 days
brew-ghost --exorcise
```

You will be presented with the list of packages to remove and prompted for confirmation `[y/N]` before any actions are taken.

---

## How It Works

`Brew-Ghost` follows a multi-phase behavioral analysis:

1. **Inventory Gathering**: Runs `brew leaves` to identify all top-level user-installed packages (ignoring dependent library packages).
2. **Behavioral Shell Analysis**: Scans `~/.zsh_history` using command timestamps to find the most recent matching entry, including histories merged from several sessions.
3. **Safety Fallbacks**:
   - If a package is never found in your history, its "last active" date falls back to its **original installation date**. This prevents newly installed packages from being flagged as ghosts.
   - For commands without timestamps, the scan uses the history file’s modification time. Missing or unreadable history leaves only installation dates. Packages with no usable date are excluded.
4. **Metadata Resolution**: Queries `brew info --json=v2` (with direct Cellar directory size calculations as a fallback) to retrieve exact disk footprints.
5. **ASCII Reporting**: Outputs a beautifully formatted table detailing name, size, and days idle.

---

## Getting Accurate Results

For `Brew-Ghost` to compute exact active days, your Zsh shell must write execution timestamps to the history file.

Add the following to your `~/.zshrc` to enable this:

```zsh
# Enable extended history timestamps (format: : <epoch>:<elapsed>;<command>)
setopt EXTENDED_HISTORY
```

> [!NOTE]
> The Homebrew formula currently installs v1.1.1. To use the updated history handling described above, run `python3 ghost.py` from a checkout of `main`. That version shows which date supports each estimate in the table. JSON includes an `activity_source` of `command_time`, `history_mtime` or `install_time`. Warnings about missing or incomplete history go to standard error, including during JSON scans.

---

## License And Open Source

Licensed under the [MIT License](license). Copyright (c) 2026 AMFI-Disable.
