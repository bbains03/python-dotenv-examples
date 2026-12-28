# Python Dotenv Examples

30 hands-on examples demonstrating environment variables,
application configuration, and configuration management.

## Getting Started

1. Install uv.
2. Run `uv sync`.
3. Copy `.env.example` to `.env` if it does not exist.

## Packages Used

| Package | Purpose |
|---|---|
| python-dotenv | Loads and reads environment configuration files. |
| os | Built-in Python module for accessing operating system environment variables. |
| io | Built-in Python module for working with input, output and file-like objects. |

## Beginner Examples (01–10)

| Example | Concept | Purpose |
|---|---|---|
| 01 | load_dotenv() | Load environment variables |
| 02 | Without loading | Understand environment variable availability |
| 03 | Default values | Provide fallback configuration |
| 04 | Type conversion | Convert string values into integers |
| 05 | Boolean configuration | Enable or disable features |
| 06 | Load status | Check whether configuration loaded |
| 07 | Custom configuration files | Select a specific environment file |
| 08 | Configuration precedence | Preserve existing environment variables |
| 09 | Override | Replace existing environment variables |
| 10 | dotenv_values() | Read configuration into a dictionary |

## Intermediate Examples (11–20)

| Example | Concept | Purpose |
|---|---|---|
| 11 | Required variables | Detect missing configuration |
| 12 | Empty variables | Validate missing and empty values |
| 13 | Exception handling | Handle invalid configuration types |
| 14 | Range validation | Validate numerical configuration limits |
| 15 | Allowed values | Restrict settings to supported options |
| 16 | Variable expansion | Construct configuration from other variables |
| 17 | Interpolation control | Read expanded or raw configuration |
| 18 | find_dotenv() | Automatically locate configuration files |
| 19 | get_key() | Retrieve individual configuration values |
| 20 | set_key() | Write configuration values programmatically |

## Practical Examples (21–30)

| Example | Concept | Purpose |
|---|---|---|
| 21 | unset_key() | Remove obsolete configuration values |
| 22 | Layered configuration | Merge multiple configuration files |
| 23 | Configuration priority | Prioritize external environment variables |
| 24 | Reusable modules | Share configuration-loading functions |
| 25 | Automated validation | Validate multiple required settings |
| 26 | Environment selection | Select development or production configuration |
| 27 | Secret validation | Verify credentials without exposing them |
| 28 | StringIO | Parse configuration from memory |
| 29 | Assertions | Test expected configuration values |
| 30 | Application startup | Load, convert and validate application settings |

## Key Takeaways

- load_dotenv() loads saved configuration settings and credentials
  from a .env file into the Python process's environment.

- os.getenv() retrieves specific values from that environment.

- Loaded environment variables are available during the lifetime
  of the Python process.

- .env files should be excluded from Git to prevent accidental exposure of credentials.

- dotenv_values() reads configuration into a dictionary without modifying the application's environment.

- Existing environment variables take priority unless override=True is specified.