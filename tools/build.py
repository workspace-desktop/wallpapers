#!/usr/bin/env python3
"""Make the wallpapers from the original photos: tools/build.py FOLDER_WITH_ORIGINALS [NAME...]

photos/wallpapers.json names the original of each one. A photo is scaled to 3840 pixels,
loses everything the camera wrote into it, such as its serial number, and gets its title,
author, licence and links. Needs Pillow.
"""
import io
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageCms, ImageOps

PHOTOS = Path(__file__).resolve().parent.parent / "photos"
WIDTH = 3840
QUALITY = 82
LICENSES = {"CC-BY-4.0": ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
            "CC0-1.0": ("CC0 1.0, public domain", "https://creativecommons.org/publicdomain/zero/1.0/")}

XMP = """<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#"
 xmlns:xmpRights="http://ns.adobe.com/xap/1.0/rights/">
<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{title}</rdf:li></rdf:Alt></dc:title>
<dc:creator><rdf:Seq><rdf:li>{name}</rdf:li></rdf:Seq></dc:creator>
<dc:rights><rdf:Alt><rdf:li xml:lang="x-default">{rights}</rdf:li></rdf:Alt></dc:rights>
<dc:relation><rdf:Bag>{links}</rdf:Bag></dc:relation>
<cc:license rdf:resource="{url}"/>
<cc:attributionName>{name}</cc:attributionName>
{home}<xmpRights:Marked>{marked}</xmpRights:Marked>
<xmpRights:WebStatement>{url}</xmpRights:WebStatement>
</rdf:Description></rdf:RDF></x:xmpmeta>
<?xpacket end="r"?>"""


def build(entry, originals):
    label, url = LICENSES[entry["license"]]
    name, links = entry["by"], [link for link in (entry.get("url"), *entry.get("links", [])) if link]
    rights = f"{name}, {label}, {url}"
    image = ImageOps.exif_transpose(Image.open(originals / entry["original"]))
    if profile := image.info.get("icc_profile"):
        image = ImageCms.profileToProfile(image, ImageCms.ImageCmsProfile(io.BytesIO(profile)),
                                          ImageCms.createProfile("sRGB"), outputMode="RGB")
    if image.width > WIDTH:
        image = image.resize((WIDTH, round(image.height * WIDTH / image.width)), Image.Resampling.LANCZOS)
    # A new picture takes nothing over from the camera.
    clean = Image.new("RGB", image.size)
    clean.paste(image)
    exif = Image.Exif()
    credit = f"{name}, {' '.join(links)}" if links else name
    exif[0x010E], exif[0x013B], exif[0x8298] = entry["title"], credit, rights
    xmp = XMP.format(
        title=escape(entry["title"]), name=escape(name), rights=escape(rights), url=url,
        home=f'<cc:attributionURL rdf:resource="{escape(links[0])}"/>\n' if links else "",
        marked="False" if entry["license"] == "CC0-1.0" else "True",
        links="".join(f"<rdf:li>{escape(link)}</rdf:li>" for link in links))
    out = PHOTOS / entry["file"]
    clean.save(out, quality=QUALITY, optimize=True, exif=exif, xmp=xmp.encode())
    print(f"{entry['file']}  {clean.width}x{clean.height}  {out.stat().st_size // 1024} KB")


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    entries = {Path(e["file"]).stem: e for e in json.loads((PHOTOS / "wallpapers.json").read_text())["wallpapers"]}
    if unknown := set(sys.argv[2:]) - entries.keys():
        sys.exit(f"build.py: wallpapers.json has no {', '.join(sorted(unknown))}")
    for name in sys.argv[2:] or entries:
        build(entries[name], Path(sys.argv[1]))


main()
