# AnonyPin

A Python utility to generate sequential PIN/wordlist files for testing and security research purposes.

**Author:** Anonypos - 2026  
**Instagram:** [@anes.__.hammouche](https://instagram.com/anes.__.hammouche)

## Features

- 🔢 Generate sequential numeric PINs with customizable length
- 📁 Save generated wordlists to custom output paths
- ⚡ Fast generation for large PIN ranges
- 🎯 Command-line interface with flexible options

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Anonypos-dz/AnonyPin.git
cd AnonyPin
```

2. Ensure you have Python 3.x installed:
```bash
python --version
```

## Usage

### Basic Command

```bash
python AnonyPin.py --output <output_path> [--length <length>]
```

### Options

| Option | Description | Required |
|--------|-------------|----------|
| `--help` | Display help message | No |
| `--output <path>` | Set the output file path for the wordlist | Yes |
| `--length <number>` | Set PIN length (default: 4) | No |

### Examples

#### Generate 4-digit PINs (default)
```bash
python AnonyPin.py --output wordlist.txt
```

#### Generate 6-digit PINs
```bash
python AnonyPin.py --output wordlist.txt --length 6
```

#### Generate 3-digit PINs
```bash
python AnonyPin.py --output pins_3digit.txt --length 3
```

#### Display help
```bash
python AnonyPin.py --help
```

## Output

The generated wordlist will contain sequential PINs, one per line. For example, with `--length 3`:

```
000
001
002
...
999
```

## Requirements

- Python 3.x
- Write permissions to the output directory

## File Size Reference

| Length | Total PINs | Approx. Size |
|--------|-----------|--------------|
| 3 | 1,000 | ~4 KB |
| 4 | 10,000 | ~50 KB |
| 5 | 100,000 | ~500 KB |
| 6 | 1,000,000 | ~5 MB |
| 7 | 10,000,000 | ~50 MB |

⚠️ **Note:** Larger PIN lengths will require more memory and disk space.

## Error Handling

- **"Error: Invalid options!"** - No arguments provided. Use `--help` for usage information.
- **"Error: Unspecified output path."** - The `--output` option is required.
- **"Error: Please specify the output path."** - No path provided after `--output`.
- **"Error: Please specify the pin length."** - Invalid pin length (must be an integer).
- **"Invalid option."** - Unknown command-line option provided.

## Disclaimer

This tool is provided for educational and authorized security testing purposes only. Users are responsible for ensuring they have proper authorization before using this tool in any context.

## License

This project is created for educational purposes.

---

**For more information or questions, contact via Instagram: @anes.__.hammouche**
