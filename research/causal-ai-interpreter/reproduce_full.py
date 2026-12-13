"""Launch the original E18 verifier from authenticated local archives."""
import hashlib
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if len(sys.argv)!=3:
        raise SystemExit("Usage: python reproduce_full.py ARCHIVE_DIR OUTPUT_DIR")
    src=Path(sys.argv[1]).resolve()
    out=Path(sys.argv[2]).resolve()
    manifest=Path(__file__).with_name("archives.sha256")
    hashes={name:digest for digest,name in (line.split(maxsplit=1) for line in manifest.read_text().splitlines() if line.strip())}
    names=("CT_CAUSAL_INTERPRETABILITY_E18_CUMULATIF.zip","CT_INTERPRETABILITE_E18_ENTREES.zip")
    for name in names:
        if sha256(src/name)!=hashes[name]:
            raise ValueError("Wrong archive: "+name)
    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="ct-e18-") as tmp:
        root=Path(tmp)
        inp=root/"inputs"; inp.mkdir()
        with zipfile.ZipFile(src/names[1]) as z:
            for name in z.namelist():
                target=(inp/name).resolve()
                if not target.is_relative_to(inp):
                    raise ValueError("Unsafe archive path")
            z.extractall(inp)
        with zipfile.ZipFile(src/names[0]) as z:
            script=root/"verify.py"
            script.write_bytes(z.read("E18/verify.py"))
            # Locate the directory containing the original flat input manifest.
            import json
            required=json.loads(z.read("E18/INPUTS.json"))
        candidates=[p.parent for p in inp.rglob("CT_COLAB_RESULTATS_P133Tzzzn.zip")]
        candidates=[p for p in candidates if all((p/n).is_file() for n in required)]
        if len(candidates)!=1:
            raise ValueError("Could not uniquely locate E18 inputs")
        subprocess.run([sys.executable,str(script),str(src/names[0]),str(candidates[0]),str(out)],check=True)

if __name__=="__main__":
    main()
