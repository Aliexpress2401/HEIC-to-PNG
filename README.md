# HEIC to PNG Converter 📸

A cross-platform Python tool to convert HEIC/HEIF images to PNG format while maintaining original quality.

## ✨ Features

- 🌍 **Cross-platform**: Works on Windows, macOS, and Linux
- 🔧 **Easy setup**: One-command installation
- 📁 **Batch conversion**: Convert entire folders at once
- 🎯 **Quality preservation**: Maintains original image quality
- 🚀 **Fast processing**: Efficient conversion using Pillow and pillow-heif
- 📋 **Command line interface**: Simple and intuitive commands

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Quick Setup

#### 🍎 macOS / 🐧 Linux
```bash
git clone https://github.com/yourusername/HEICtoPNG.git
cd HEICtoPNG
chmod +x setup.sh
./setup.sh
```

#### 🪟 Windows
```cmd
git clone https://github.com/yourusername/HEICtoPNG.git
cd HEICtoPNG
setup.bat
```

### Manual Installation
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 🚀 Usage

### Single File Conversion

#### macOS/Linux:
```bash
./run.sh image.heic
./run.sh image.heic -o output.png
```

#### Windows:
```cmd
run.bat image.heic
run.bat image.heic -o output.png
```

### Batch Conversion

Convert all HEIC files in a directory:

#### macOS/Linux:
```bash
./run.sh /path/to/photos --batch
./run.sh /path/to/photos -o /path/to/output --batch
```

#### Windows:
```cmd
run.bat C:\path\to\photos --batch
run.bat C:\path\to\photos -o C:\path\to\output --batch
```

### Direct Python Usage
```bash
# Activate virtual environment first
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Single file
python heic_to_png.py image.heic

# Batch conversion
python heic_to_png.py /path/to/photos --batch

# Custom output
python heic_to_png.py image.heic -o converted.png

# Help
python heic_to_png.py --help
```

## 💡 Examples

### Convert a single iPhone photo
```bash
# macOS/Linux
./run.sh IMG_1234.heic

# Windows
run.bat IMG_1234.heic
```

### Convert all photos from iPhone export
```bash
# macOS/Linux
./run.sh ~/Pictures/iPhone_Export --batch

# Windows
run.bat C:\Users\%USERNAME%\Pictures\iPhone_Export --batch
```

### Convert with custom output directory
```bash
# macOS/Linux
./run.sh ~/Pictures/HEIC_Photos -o ~/Pictures/PNG_Photos --batch

# Windows
run.bat C:\Pictures\HEIC_Photos -o C:\Pictures\PNG_Photos --batch
```

## 🎯 Drag & Drop Usage

You can drag and drop files directly into the terminal:

1. Open terminal/command prompt
2. Type the base command: `./run.sh ` (with space) or `run.bat ` (with space)
3. Drag your HEIC file or folder into the terminal
4. Press Enter

## 📋 Command Line Options

```
usage: heic_to_png.py [-h] [-o OUTPUT] [-b] input

Convert HEIC images to PNG format

positional arguments:
  input                 Input HEIC file or directory

optional arguments:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output PNG file or directory
  -b, --batch           Batch convert all HEIC files in directory
```

## 📁 Project Structure

```
HEICtoPNG/
├── heic_to_png.py      # Main conversion script
├── requirements.txt    # Python dependencies
├── setup.sh           # Setup script for macOS/Linux
├── setup.bat          # Setup script for Windows
├── run.sh             # Run script for macOS/Linux
├── run.bat            # Run script for Windows
├── ISTRUZIONI.txt     # Italian instructions
├── README.md          # This file
└── venv/              # Virtual environment (created after setup)
```

## 🔧 Dependencies

- **Pillow** (>=10.0.0): Python Imaging Library
- **pillow-heif** (>=0.13.0): HEIF support for Pillow

## 🐛 Troubleshooting

### Common Issues

**"Command not found" error:**
- Make sure you're in the correct directory
- On macOS/Linux, ensure scripts are executable: `chmod +x setup.sh run.sh`

**Import errors:**
- Run the setup script again: `./setup.sh` or `setup.bat`
- Check if Python 3.7+ is installed: `python --version`

**Permission denied:**
- On macOS/Linux: `chmod +x *.sh`
- On Windows: Run command prompt as administrator

**Virtual environment issues:**
- Delete `venv` folder and run setup script again
- Ensure Python and pip are properly installed

### Supported Formats

**Input:** HEIC, HEIF
**Output:** PNG

### Platform Compatibility

| Platform | Status | Tested Versions |
|----------|--------|----------------|
| macOS    | ✅     | 10.15+         |
| Windows  | ✅     | 10, 11         |
| Linux    | ✅     | Ubuntu 20.04+  |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Pillow](https://pillow.readthedocs.io/) - Python Imaging Library
- [pillow-heif](https://github.com/bigcat88/pillow_heif) - HEIF support for Pillow
- Apple for creating the HEIC format (even though it's sometimes a pain to work with 😄)

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Open an issue on GitHub
3. Make sure to include your operating system and Python version

---

**Made with ❤️ for everyone who's tired of HEIC files not opening everywhere!**# HEIC-to-PNG
