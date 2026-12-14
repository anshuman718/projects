from collections import Counter
from pathlib import Path
import html5lib
import re

path = Path(r"C:\Users\DELL\Music\projects\Websites\history unmodified.html")
source = path.read_text(encoding="utf-8")
parser = html5lib.HTMLParser(strict=False)
document = parser.parse(source)

print("parse_errors:", len(parser.errors))
for error in parser.errors[:50]:
    print(error)

elements = list(document.iter())
tagged_elements = [element for element in elements if isinstance(element.tag, str)]
ids = Counter(element.attrib.get("id") for element in tagged_elements if element.attrib.get("id"))
empty_ids = [element for element in tagged_elements if "id" in element.attrib and element.attrib["id"] == ""]

print("empty_ids:", len(empty_ids))
print("duplicate_ids:", [(key, count) for key, count in ids.items() if count > 1][:50])

images = [element for element in tagged_elements if element.tag.endswith("}img")]
print("images:", len(images))
print("images_missing_alt:", sum("alt" not in image.attrib for image in images))
print("images_missing_dimensions:", sum("width" not in image.attrib or "height" not in image.attrib for image in images))

print("root_relative_assets:", len(re.findall(r'(?:src|href)="/(?!/)', source)))
