"""Bundle an independent Skill and full source release. Standard library only."""
import pathlib, shutil, zipfile
root=pathlib.Path(__file__).resolve().parent
skill=root/"skill"/"atlas-aesthetic-core"
for name in ["atlas_aesthetics","references"]:
 dest=skill/name
 if dest.exists(): shutil.rmtree(dest)
 shutil.copytree(root/name,dest,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
shutil.copyfile(root/"LICENSE",skill/"LICENSE")
out=root/"release"
out.mkdir(exist_ok=True)
def pack(base, dest, prefix):
 with zipfile.ZipFile(dest,"w",zipfile.ZIP_DEFLATED) as z:
  for p in sorted(base.rglob("*")):
   rel=p.relative_to(base)
   if not p.is_file() or any(part in {".git","__pycache__","release",".venv"} for part in rel.parts) or p.suffix==".pyc":continue
   z.write(p,pathlib.Path(prefix)/rel)
pack(skill,out/"atlas-aesthetic-core-skill.zip","atlas-aesthetic-core")
pack(root,out/"atlas-aesthetic-core-source.zip","atlas-aesthetic-core")
for path in out.glob("*.zip"):
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  print(path.name,len(z.namelist()),path.stat().st_size)
