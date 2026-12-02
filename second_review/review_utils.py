"""Text helpers for a source review, independent of prior target-label import."""
import re


def sentence_units(text):
    # Field-name-led sentences can start lowercase. Protect common abbreviations.
    raw=re.split(r'(?<=[.!?])\s+(?=[A-Za-z])',text.strip());out=[]
    for piece in raw:
        if out and re.search(r'(?:\b(?:U\.S|i\.e|e\.g|Dr|Mr|Ms)|\b[A-Z])\.$',out[-1]):
            out[-1]+=' '+piece
        else:out.append(piece)
    return [x.strip() for x in out if x.strip()]
