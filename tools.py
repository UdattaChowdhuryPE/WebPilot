TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "open_url",
            "description": "Open a URL in the browser",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string"}
                },
                "required": ["url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "click",
            "description": "Click an element using a CSS selector",
            "parameters": {
                "type": "object",
                "properties": {
                    "selector": {"type": "string"}
                },
                "required": ["selector"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "type_text",
            "description": "Type text into an input field using a CSS selector",
            "parameters": {
                "type": "object",
                "properties": {
                    "selector": {"type": "string"},
                    "text": {"type": "string"}
                },
                "required": ["selector", "text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "extract_text",
            "description": "Extract visible text from a given CSS selector",
            "parameters": {
                "type": "object",
                "properties": {
                    "selector": {"type": "string"}
                },
                "required": ["selector"]
            }
        }
    },
    {
    "type": "function",
    "function": {
        "name": "get_page_state",
        "description": "Get current page URL and visible interactive elements.",
        "parameters": {
            "type": "object",
            "properties": {},
        }
    }
}

]
