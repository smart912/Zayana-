"""Set the exact KDP cover size and document metadata on the printed PDFs."""
import os
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
from build import COVER_W_IN, COVER_H_IN, TITLE, AUTHOR, SUBTITLE

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")
for name, exact in (("Interior", None), ("Cover", (COVER_W_IN * 72, COVER_H_IN * 72))):
    r = PdfReader(os.path.join(B, name + ".pdf"))
    w = PdfWriter(clone_from=r)
    if exact:
        for p in w.pages:
            box = RectangleObject([0, 0, exact[0], exact[1]])
            p.mediabox = box; p.cropbox = box; p.trimbox = box; p.bleedbox = box
    w.add_metadata({"/Title": f"{TITLE} — {name}", "/Author": AUTHOR, "/Subject": SUBTITLE, "/Creator": AUTHOR})
    w.write(os.path.join(B, name + ".pdf"))
