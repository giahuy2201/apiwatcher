from jsonpath_ng import parse as jsonpath_parse

def extract_field(data, expr: str):
    """Return first match for a JSONPath expression, or None"""
    try:
        jsonpath_expr = jsonpath_parse(expr)
        matches = [m.value for m in jsonpath_expr.find(data)]
        return matches[0] if matches else None
    except Exception as e:
        return f"jsonpath_error: {e}"
