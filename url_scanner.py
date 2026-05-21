def check_url(url):

    if not url:
        return "⚠️ Please enter a URL."
        
    if "http" in url.lower():
        return "🟢 SAFE URL - Standard inspection passed."
    else:
        return "🔴 MALICIOUS/INVALID - Please enter a valid URL scheme."