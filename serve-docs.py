#!/usr/bin/env python3
"""
Simple HTTP server for serving API documentation.
Serves the docs directory and spec files for Swagger UI.
Converts README.md to HTML and serves it as the index page.
"""

import http.server
import socketserver
import os
import sys
import re
from pathlib import Path
from urllib.parse import unquote

# Get the directory where this script is located
SCRIPT_DIR = Path(__file__).parent.absolute()
PORT = 8000

# Try to import markdown, fall back to simple HTML if not available
try:
    import markdown
    MARKDOWN_AVAILABLE = True
except ImportError:
    MARKDOWN_AVAILABLE = False

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler to set CORS headers, proper MIME types, and serve README as index."""
    
    def do_GET(self):
        """Handle GET requests, including README.md conversion."""
        # Handle root path - serve README as HTML
        if self.path == '/' or self.path == '/index.html':
            self.serve_readme()
            return
        
        # Handle markdown files - convert to HTML
        if self.path.endswith('.md'):
            self.serve_markdown()
            return
        
        # Default behavior for other files
        super().do_GET()
    
    def convert_markdown_links(self, html_content):
        """Ensure all markdown-style links are converted to HTML links."""
        # Pattern for markdown links: [text](url)
        def replace_link(match):
            text = match.group(1)
            url = match.group(2)
            return f'<a href="{url}">{text}</a>'
        
        # Replace any remaining markdown links that weren't converted
        pattern = r'\[([^\]]+)\]\(([^)]+)\)'
        html_content = re.sub(pattern, replace_link, html_content)
        
        # Remove any inline color styles from <a> tags that might override our CSS
        # This removes style="color: ..." from anchor tags
        html_content = re.sub(
            r'<a([^>]*)\s+style="[^"]*color[^"]*"([^>]*)>',
            r'<a\1\2>',
            html_content
        )
        html_content = re.sub(
            r'<a([^>]*)\s+style="[^"]*"([^>]*)>',
            r'<a\1\2>',
            html_content
        )
        
        return html_content
    
    def serve_readme(self):
        """Convert README.md to HTML and serve it."""
        readme_path = SCRIPT_DIR / 'README.md'
        
        if not readme_path.exists():
            self.send_error(404, "README.md not found")
            return
        
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                markdown_content = f.read()
            
            # Convert markdown to HTML
            if MARKDOWN_AVAILABLE:
                try:
                    html_content = markdown.markdown(
                        markdown_content,
                        extensions=['fenced_code', 'tables', 'toc', 'extra']
                    )
                except Exception:
                    # Fallback to basic extensions if 'extra' is not available
                    try:
                        html_content = markdown.markdown(
                            markdown_content,
                            extensions=['fenced_code', 'tables', 'toc']
                        )
                    except Exception:
                        # Ultimate fallback - basic markdown
                        html_content = markdown.markdown(markdown_content)
            else:
                # Fallback: wrap markdown in pre tags
                html_content = f'<pre>{markdown_content}</pre>'
            
            # Ensure all links are properly converted (double-check)
            html_content = self.convert_markdown_links(html_content)
            
            # Wrap in a nice HTML page
            full_html = self.get_html_wrapper(html_content)
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(full_html.encode('utf-8'))
            
        except Exception as e:
            self.send_error(500, f"Error reading README: {str(e)}")
    
    def serve_markdown(self):
        """Convert a markdown file to HTML and serve it."""
        # Get the file path
        file_path = unquote(self.path).lstrip('/')
        md_path = SCRIPT_DIR / file_path
        
        if not md_path.exists() or not md_path.is_file():
            self.send_error(404, "File not found")
            return
        
        try:
            with open(md_path, 'r', encoding='utf-8') as f:
                markdown_content = f.read()
            
            # Convert markdown to HTML
            if MARKDOWN_AVAILABLE:
                try:
                    html_content = markdown.markdown(
                        markdown_content,
                        extensions=['fenced_code', 'tables', 'toc', 'extra']
                    )
                except Exception:
                    # Fallback to basic extensions if 'extra' is not available
                    try:
                        html_content = markdown.markdown(
                            markdown_content,
                            extensions=['fenced_code', 'tables', 'toc']
                        )
                    except Exception:
                        # Ultimate fallback - basic markdown
                        html_content = markdown.markdown(markdown_content)
            else:
                html_content = f'<pre>{markdown_content}</pre>'
            
            # Ensure all links are properly converted (double-check)
            html_content = self.convert_markdown_links(html_content)
            
            # Wrap in HTML page
            full_html = self.get_html_wrapper(html_content, title=md_path.stem)
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(full_html.encode('utf-8'))
            
        except Exception as e:
            self.send_error(500, f"Error reading file: {str(e)}")
    
    def get_html_wrapper(self, content, title="Detroit Aero Specs"):
        """Generate HTML wrapper with styling."""
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
    <meta http-equiv="Pragma" content="no-cache">
    <meta http-equiv="Expires" content="0">
    <title>{title}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5 !important;
            padding: 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: #ffffff !important;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #1a1a1a;
            border-bottom: 3px solid #1a1a1a;
            padding-bottom: 10px;
            margin-bottom: 20px;
        }}
        h2 {{
            color: #2a2a2a;
            margin-top: 30px;
            margin-bottom: 15px;
            border-bottom: 2px solid #ecf0f1;
            padding-bottom: 8px;
        }}
        h3 {{
            color: #555;
            margin-top: 25px;
            margin-bottom: 12px;
        }}
        a, a:link {{
            color: #ffffff !important;
            text-decoration: underline !important;
            cursor: pointer !important;
        }}
        a:hover {{
            color: #0066cc !important;
            text-decoration: underline !important;
        }}
        a:visited {{
            color: #551a8b !important;
        }}
        a:active {{
            color: #0066cc !important;
        }}
        /* Ensure links inside any element are styled correctly */
        .container a, .container a:link {{
            color: #ffffff !important;
            text-decoration: underline !important;
        }}
        /* Prevent any element from blocking link clicks */
        * {{
            pointer-events: auto;
        }}
        a {{
            pointer-events: auto !important;
            display: inline !important;
        }}
        /* Force all links to be white - most specific selectors */
        html body .container a,
        html body .container a:link,
        html body .container a:visited:not(:hover),
        body .container a,
        body .container a:link,
        .container a,
        .container a:link,
        a:not(:hover):not(:active) {{
            color: #ffffff !important;
            text-decoration: underline !important;
        }}
        /* Override any blue colors */
        a[style*="blue"],
        a[style*="#2c3e50"],
        a[style*="#34495e"],
        a[style*="#0066cc"] {{
            color: #ffffff !important;
        }}
        code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
        }}
        pre {{
            background: #1e1e1e;
            color: #d4d4d4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            margin: 15px 0;
        }}
        pre code {{
            background: transparent;
            padding: 0;
            color: inherit;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 15px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background: #1a1a1a;
            color: white;
        }}
        tr:nth-child(even) {{
            background: #f9f9f9;
        }}
        ul, ol {{
            margin-left: 20px;
            margin-bottom: 15px;
        }}
        li {{
            margin-bottom: 8px;
        }}
        blockquote {{
            border-left: 4px solid #1a1a1a;
            padding-left: 15px;
            margin: 15px 0;
            color: #666;
            font-style: italic;
        }}
        .quick-links {{
            background: #ecf0f1;
            padding: 20px;
            border-radius: 5px;
            margin: 20px 0;
        }}
        .quick-links h3 {{
            margin-top: 0;
        }}
        .quick-links ul {{
            list-style: none;
            margin-left: 0;
        }}
        .quick-links li {{
            margin: 10px 0;
        }}
        .quick-links a {{
            font-weight: 500;
        }}
    </style>
</head>
<body>
    <div class="container">
        {content}
    </div>
    <style>
        /* Final override - ensure links are white */
        a, a:link, a:visited {{
            color: #ffffff !important;
            text-decoration: underline !important;
        }}
        a:hover {{
            color: #0066cc !important;
        }}
        body {{
            background: #f5f5f5 !important;
        }}
        .container {{
            background: #ffffff !important;
        }}
    </style>
    <script>
        // Force link colors on page load
        (function() {{
            function forceLinkColors() {{
                var links = document.querySelectorAll('a');
                for (var i = 0; i < links.length; i++) {{
                    var link = links[i];
                    if (!link.matches(':hover') && !link.matches(':active')) {{
                        link.style.color = '#ffffff';
                        link.style.textDecoration = 'underline';
                    }}
                }}
            }}
            // Run immediately
            forceLinkColors();
            // Run after DOM is ready
            if (document.readyState === 'loading') {{
                document.addEventListener('DOMContentLoaded', forceLinkColors);
            }}
            // Run after page fully loads
            window.addEventListener('load', forceLinkColors);
        }})();
    </script>
</body>
</html>"""
    
    def end_headers(self):
        # Add CORS headers to allow Swagger UI to fetch the spec files
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        # Set proper MIME type for JSON files (even with .yaml extension)
        if self.path.endswith('.yaml') or self.path.endswith('.json'):
            self.send_header('Content-Type', 'application/json')
        super().end_headers()
    
    def do_OPTIONS(self):
        """Handle OPTIONS request for CORS preflight."""
        self.send_response(200)
        self.end_headers()

def main():
    """Start the HTTP server."""
    os.chdir(SCRIPT_DIR)
    
    try:
        with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
            markdown_status = "✓ Available" if MARKDOWN_AVAILABLE else "✗ Not available (install markdown for better rendering)"
            print(f"""
╔══════════════════════════════════════════════════════════════╗
║          AeroPulse API Documentation Server                  ║
╚══════════════════════════════════════════════════════════════╝

Server running at:
  • Home Page:        http://localhost:{PORT}/
  • Edge API Docs:    http://localhost:{PORT}/docs/edge-api-docs.html
  • Backend API Docs: http://localhost:{PORT}/docs/backend-api-docs.html

Markdown rendering: {markdown_status}

Press Ctrl+C to stop the server.
""")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        sys.exit(0)
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"\nError: Port {PORT} is already in use.")
            print(f"Please stop the other server or use a different port.")
            print(f"You can specify a different port by editing PORT in this script.")
        else:
            print(f"\nError starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
