export const siteConfig = {
  "title": "Brew-Ghost",
  "repoUrl": "https://github.com/AMFI-Disable/Brew-Ghost",
  "category": "CLI & Developer Tool",
  "accent": "#FBC02D",
  "tagline": "Review Homebrew formulae that may be idle using local Zsh history and installation dates. The default threshold is 90 days.",
  "primaryCta": {
    "label": "Install via Homebrew",
    "href": "#quick-start"
  },
  "secondaryCta": {
    "label": "View on GitHub",
    "href": "https://github.com/AMFI-Disable/Brew-Ghost"
  },
  "quickCmd": "brew tap AMFI-Disable/tap && brew install brew-ghost",
  "features": [
    {
      "title": "90-Day Behavioral Audit",
      "desc": "Compares installed Homebrew formulae with commands recorded in ~/.zsh_history."
    },
    {
      "title": "Read-Only Scan by Default",
      "desc": "Running brew-ghost inspects your cellar safely without uninstalling a single package."
    },
    {
      "title": "Dependency-Aware Exorcise",
      "desc": "Lists Homebrew leaves and asks for confirmation before uninstalling the displayed candidates."
    },
    {
      "title": "Zero External Dependencies",
      "desc": "Lightweight Python script distributed cleanly via the official AMFI-Disable/tap Homebrew tap."
    }
  ],
  "steps": [
    {
      "title": "Parse Shell History",
      "desc": "Reads dated Zsh commands and matches them to formula names and their executables."
    },
    {
      "title": "Map Homebrew Cellar",
      "desc": "Uses installation dates when there is no matching command in the available history."
    },
    {
      "title": "Safe Interactive Purge",
      "desc": "Reports idle 'ghost' packages with reclamation estimates and optional guided removal."
    }
  ],
  "installCmds": [
    {
      "label": "Homebrew Tap (Recommended)",
      "cmd": "brew tap AMFI-Disable/tap && brew install brew-ghost"
    },
    {
      "label": "Run Read-Only Scan",
      "cmd": "brew-ghost"
    }
  ],
  "requirements": [
    "macOS or Linux with Homebrew",
    "Zsh extended history for dated command matches",
    "Python 3.10+"
  ],
  "hubName": "AMFI Terminal",
  "hubHash": "terminal",
  "previewTabs": [
    {
      "tab": "90-Day Audit",
      "title": "Shell History Correlation",
      "body": "Checks Zsh history for formula names and the commands they install."
    },
    {
      "tab": "Read-Only Scan",
      "title": "Safe Default Mode",
      "body": "Running brew-ghost reports idle packages and disk savings without uninstalling anything."
    },
    {
      "tab": "Guided Exorcise",
      "title": "Dependency-Aware Purge",
      "body": "Review the candidate list, then confirm the whole list or cancel."
    }
  ]
} as const;
