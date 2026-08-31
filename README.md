# Free Stock Images MCP Server

A Model Context Protocol (MCP) server that provides access to multiple free
stock image sources including Unsplash, Pexels, Pixabay, Freepik, Burst, and
StockVault. 

## Features

- 🎨 **Multiple Sources**: Access 6 popular free stock image platforms
- 🔍 **Smart Search**: Search across all sources with a single query
- 🔗 **Direct Links**: Get direct URLs to browse and download images  
- 📋 **License Info**: Guidance on checking license requirements
- 🚀 **Fast & Simple**: Lightweight server with minimal dependencies
- 🔒 **Type Safe**: Comprehensive type hints with TypedDict for better development experience
- 🔌 **API Integration**: Uses `requests` library for real API calls when API keys are configured
- ⚡ **Smart Fallback**: Falls back to web search links when APIs are unavailable

## Supported Stock Image Sources

| Source         | Description                               | License Type     |
| -------------- | ----------------------------------------- | ---------------- |
| **Unsplash**   | Beautiful free photos & images            | Unsplash License |
| **Pexels**     | Free stock photos & royalty free images   | Pexels License   |
| **Pixabay**    | Stunning royalty-free images & stock      | Pixabay License  |
| **Freepik**    | Free vectors, stock photos, PSD and icons | Freepik License  |
| **Burst**      | Free stock photos for commercial use      | CC0              |
| **StockVault** | Free graphics and photos                  | Various          |

## Quick Start

### Installation

Requires Python 3.10 or newer.

#### macOS / Linux

```bash
git clone https://github.com/xcollantes/free-stock-images-mcp.git
cd free-stock-images-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

#### Windows (PowerShell)

```powershell
git clone https://github.com/xcollantes/free-stock-images-mcp.git
cd free-stock-images-mcp
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> If PowerShell blocks the activation script, run
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first, or use
> `.venv\Scripts\activate.bat` from `cmd.exe` instead.

### Usage with Claude Desktop

1. Add to your Claude Desktop config file:

**On macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**On Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

**macOS / Linux**

```json
{
  "mcpServers": {
    "free-stock-images": {
      "command": "/path/to/free-stock-images-mcp/.venv/bin/python",
      "args": ["/path/to/free-stock-images-mcp/run_server.py"]
    }
  }
}
```

**Windows**

```json
{
  "mcpServers": {
    "free-stock-images": {
      "command": "C:\\path\\to\\free-stock-images-mcp\\.venv\\Scripts\\python.exe",
      "args": ["C:\\path\\to\\free-stock-images-mcp\\run_server.py"]
    }
  }
}
```

Use `run_server.py` rather than `src/server.py`: it puts the project root
ahead of `src/` on `sys.path` (so `src/types.py` cannot shadow the standard
library `types` module) and makes the server independent of the working
directory it is launched from.

2. Restart Claude Desktop

### Usage with Other MCP Clients

Run the server directly:

```bash
python run_server.py
```

### Usage with Claude Code

Register the server once and it is available in every project:

**macOS / Linux**

```bash
claude mcp add --scope user free-stock-images -- /path/to/free-stock-images-mcp/.venv/bin/python /path/to/free-stock-images-mcp/run_server.py
```

**Windows (PowerShell)**

```powershell
claude mcp add --scope user free-stock-images -- "C:\path\to\free-stock-images-mcp\.venv\Scripts\python.exe" "C:\path\to\free-stock-images-mcp\run_server.py"
```

Verify with `claude mcp get free-stock-images`.

## API Configuration (Optional)

For enhanced functionality with actual image data, configure API keys:

#### Option A: a `.env` file (recommended)

Copy `.env.example` to `.env` in the project root and fill in the keys. The
server loads it relative to its own location, so it works no matter which
directory the MCP client launches it from. `.env` is gitignored.

```ini
# Unsplash (https://unsplash.com/developers) -- use the Access Key, not the Secret Key
UNSPLASH_ACCESS_KEY=your_access_key_here
# Pexels (https://www.pexels.com/api/)
PEXELS_API_KEY=your_api_key_here
# Pixabay (https://pixabay.com/api/docs/)
PIXABAY_API_KEY=your_api_key_here
```

#### Option B: environment variables

Real environment variables take precedence over `.env`.

**macOS / Linux**

```bash
export UNSPLASH_ACCESS_KEY=your_access_key_here
export PEXELS_API_KEY=your_api_key_here
export PIXABAY_API_KEY=your_api_key_here
```

**Windows (PowerShell)**

```powershell
$env:UNSPLASH_ACCESS_KEY = "your_access_key_here"
$env:PEXELS_API_KEY = "your_api_key_here"
$env:PIXABAY_API_KEY = "your_api_key_here"
```

To persist them across sessions on Windows, use
`setx UNSPLASH_ACCESS_KEY "your_access_key_here"` and open a new terminal.

API keys are never written to the logs: a redaction filter on the root logger
strips them from every record, which matters because Pixabay accepts its key
only as a query parameter and it would otherwise appear in request URLs.

**Benefits of API Configuration:**
- Get actual image URLs and metadata
- Access image dimensions, author info, and download links
- Faster, more structured results
- Higher quality search results

**Without API keys:** Falls back to web search links (still fully functional!)

## Available Tools

### 1. `search_stock_images`

Search for stock images across multiple sources.

**Parameters:**

- `query` (required): Search term (e.g., "sunset", "business meeting")
- `sources` (optional): Array of source IDs to search (default: all sources)
- `limit` (optional): Max results per source (default: 5, max: 20)

**Example:**

```json
{
  "query": "mountain landscape",
  "sources": ["unsplash", "pexels", "pixabay"],
  "limit": 3
}
```

### 2. `get_stock_image_sources`

Get information about available stock image sources.

### 3. `check_api_status`

Check the configuration status of API keys for all sources. Shows which APIs are properly configured and provides setup instructions.

**Example API Status Output:**

```text
# API Configuration Status

## Unsplash
✅ **API Endpoint:** https://api.unsplash.com/search/photos
✅ **API Key (UNSPLASH_ACCESS_KEY):** Configured (abc12345...)

## Pexels  
✅ **API Endpoint:** https://api.pexels.com/v1/search
❌ **API Key (PEXELS_API_KEY):** Not found in environment

## Freepik
❌ **API Status:** No public API available
🔗 **Fallback:** Web search links only
```

## Available Resources

Access information about stock image sources:

- `stock-images://unsplash` - Unsplash information
- `stock-images://pexels` - Pexels information
- `stock-images://pixabay` - Pixabay information
- `stock-images://freepik` - Freepik information
- `stock-images://burst` - Burst information
- `stock-images://stockvault` - StockVault information

## Development

### Setup Development Environment

#### macOS / Linux

```bash
git clone https://github.com/xcollantes/free-stock-images-mcp.git
cd free-stock-images-mcp
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

#### Windows (PowerShell)

```powershell
git clone https://github.com/xcollantes/free-stock-images-mcp.git
cd free-stock-images-mcp
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
```

### Project Structure

```
free-stock-images-mcp/
├── src/
│   ├── __init__.py        # Package initialization
│   ├── server.py          # Main MCP server with requests-based API integration
│   └── types.py           # Type definitions (TypedDict classes)
├── run_server.py          # Stdio entry point used by MCP clients
├── requirements.txt       # Python dependencies (mcp, requests, pydantic, python-dotenv)
├── pyproject.toml        # Project configuration
├── test_server.py        # Test script
├── example_usage.py      # Usage examples
├── README.md             # This file
├── LICENSE               # MIT License
├── .env.example           # Template for API keys
└── .gitignore             # Git ignore rules
```

### Adding New Stock Image Sources

1. Add the new source to `STOCK_IMAGE_SOURCES` in `server.py`:

```python
STOCK_IMAGE_SOURCES = {
    # ... existing sources ...
    "newsource": {
        "name": "New Source",
        "base_url": "https://newsource.com/search/",
        "description": "Description of new source"
    }
}
```

2. Test the integration
3. Update the README documentation

### Testing

```bash
# Run the server directly for testing
python run_server.py

# Test with MCP inspector (if available)
npx @modelcontextprotocol/inspector python run_server.py

# Run the test suite
python test_server.py

# Run usage examples
python example_usage.py
```

## License Requirements

⚠️ **Important**: Always check the license requirements for each stock image source:

- **Unsplash**: Generally free for commercial and personal use, attribution appreciated
- **Pexels**: Free for commercial and personal use, attribution not required but appreciated
- **Pixabay**: Free for commercial and personal use under Pixabay License
- **Freepik**: Free with attribution required, or premium license available
- **Burst**: CC0 license - completely free for any use
- **StockVault**: Various licenses - check individual image licensing

Always verify the current license terms on each platform before using images in your projects.

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-feature`
3. Make changes and test thoroughly
4. Commit with clear messages: `git commit -m "Add new stock image source"`
5. Push to branch: `git push origin feature/new-feature`
6. Create a Pull Request

## Troubleshooting

### Common Issues

**Q: "Module 'mcp' not found"**
A: Install the MCP package: `pip install mcp`

**Q: "Server not responding in Claude Desktop"**
A: Check that the path in `claude_desktop_config.json` is absolute and correct

**Q: "No results returned"**
A: Verify your internet connection and try a different search query

**Q: "Permission denied"**
A: On macOS/Linux, ensure the entry point is executable: `chmod +x run_server.py`.
On Windows this does not apply; point the client at `.venv\Scripts\python.exe`
instead of relying on the file being directly runnable.

**Q: "AttributeError: 'Server' object has no attribute 'list_tools'"**
A: You have `mcp` 2.x installed, which removed the low-level decorator API this
server uses. Reinstall with the pinned range: `pip install -r requirements.txt`.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with the [Model Context Protocol](https://modelcontextprotocol.io/)
- Thanks to all the free stock image platforms for providing amazing content
- Inspired by the MCP community and examples
