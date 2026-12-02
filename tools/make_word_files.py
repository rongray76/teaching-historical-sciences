"""Make the editable Word versions of the student handouts and classroom materials.

Writes downloads/word/*.docx. Run after build.py:  python3 tools/make_word_files.py
"""
import pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
data = subprocess.run([sys.executable, str(root / "tools/export_docx_data.py")], capture_output=True, text=True, check=True).stdout
tmp = pathlib.Path("/tmp/ths-docs.json"); tmp.write_text(data)
subprocess.run(["node", str(root / "tools/make_docx.js"), str(tmp)], check=True)
