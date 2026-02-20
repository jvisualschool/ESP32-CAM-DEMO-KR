import gzip
import os

ui_path = 'UI.html'
header_path = 'include/camera_index.h'

with open(ui_path, 'r', encoding='utf-8') as f:
    html = f.read()

html_bytes = html.encode('utf-8')
compressed = gzip.compress(html_bytes, compresslevel=9)

elements = [f'0x{b:02x}' for b in compressed]
chunks = []
for i in range(0, len(elements), 16):
    chunks.append(', '.join(elements[i:i+16]))
formatted_hex = ',\n  '.join(chunks)

header_content = f'''
#ifndef _CAMERA_INDEX_H_
#define _CAMERA_INDEX_H_
#include <stdint.h>
#define index_ov3660_html_gz_len {len(compressed)}
const uint8_t index_ov3660_html_gz[] = {{
  {formatted_hex}
}};

#define index_ov5640_html_gz_len {len(compressed)}
const uint8_t index_ov5640_html_gz[] = {{
  {formatted_hex}
}};

#define index_ov2640_html_gz_len {len(compressed)}
const uint8_t index_ov2640_html_gz[] = {{
  {formatted_hex}
}};
#endif
'''

with open(header_path, 'w', encoding='utf-8') as f:
    f.write(header_content)

print(f"Header updated! Size: {len(compressed)}")
