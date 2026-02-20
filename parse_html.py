import re
import zlib

with open('include/camera_index.h', 'r') as f:
    content = f.read()

match = re.search(r'index_ov2640_html_gz\[\] = {([^}]+)}', content)
if match:
    hex_str = match.group(1)
    # Split by comma and filter empty and non hex
    hex_list = [int(x.strip(), 16) for x in hex_str.split(',') if x.strip()]
    buffer = bytes(hex_list)
    html = zlib.decompress(buffer, 16 + zlib.MAX_WBITS)
    with open('UI_original.html', 'wb') as f:
        f.write(html)
