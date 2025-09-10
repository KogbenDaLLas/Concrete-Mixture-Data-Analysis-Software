import re

def extract_technical_property(text):
    patterns = [
        r'Технический результат\s*[-–—:]\s*([^\n\.]+)',
        r'Техническим результатом\s*(?:является|обеспечивается|являются)?\s*[-–—:]*\s*([^\n\.]+)',
        r'Достигаемый технический результат\s*[-–—:]\s*([^\n\.]+)',
        r'Технический результат состоит в\s*([^\n\.]+)',
        r'Технический эффект\s*[-–—:]\s*([^\n\.]+)',
        r'Технический результат изобретения заключается в\s*([^\n\.]+)',
        r'Техническое решение заключается в\s*([^\n\.]+)',
        r'Достигаемый эффект\s*[-–—:]\s*([^\n\.]+)',
        r'Основным результатом является\s*([^\n\.]+)',
    ]

    found_props = []
    for pattern in patterns:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        for match in matches:
            clean = match.strip(" .\n\r\t-–—")
            if clean:
                found_props.append(clean)
    return found_props
