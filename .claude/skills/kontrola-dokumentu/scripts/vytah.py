#!/usr/bin/env python3
"""Print a PDF's text and its form fields (name, label nearby, value) as JSON.

Run:  python3 vytah.py <file.pdf>
Needs poppler (pdftotext). Form fields need pypdf; if it is missing the
script prints the text only and says so. Install once, outside any repo:
  python3 -m venv ~/.venvs/pdf && ~/.venvs/pdf/bin/pip install pypdf
The script re-runs itself with that venv when it exists.
"""
import json, os, subprocess, sys

VENV_PY = os.path.expanduser("~/.venvs/pdf/bin/python")


def main(path):
    out = {"file": path}
    try:
        out["text"] = subprocess.run(["pdftotext", "-layout", path, "-"],
                                     capture_output=True, text=True, check=True).stdout
    except Exception as e:  # poppler missing or unreadable file
        out["text_error"] = str(e)
    try:
        import pypdf
    except ImportError:
        if os.path.exists(VENV_PY) and sys.executable != VENV_PY:
            os.execv(VENV_PY, [VENV_PY, "-I", __file__, path])
        out["fields_error"] = "pypdf not installed, see the docstring"
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return
    r = pypdf.PdfReader(path)
    fields = []
    for i, page in enumerate(r.pages):
        for a in page.get("/Annots") or []:
            a = a.get_object()
            if a.get("/Subtype") != "/Widget":
                continue
            par = a.get("/Parent")
            par = par.get_object() if par else {}
            name = a.get("/T") or par.get("/T")
            ft = a.get("/FT") or par.get("/FT")
            val = a.get("/V") if a.get("/V") is not None else par.get("/V")
            if ft == "/Btn":
                val = str(a.get("/AS", val))
            fields.append({"page": i + 1, "name": str(name), "type": str(ft),
                           "rect": [round(float(x)) for x in a.get("/Rect", [])],
                           "value": None if val is None else str(val)})
    out["fields"] = fields
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: vytah.py <file.pdf>")
    main(sys.argv[1])
