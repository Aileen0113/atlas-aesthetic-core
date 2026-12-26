import argparse
import json
import sys
from pathlib import Path
from .core import check_library, brief, audit_template, score, load_library, load_profiles

def main(argv=None):
    parser=argparse.ArgumentParser(prog="atlas-aesthetics",description="框架无关、可溯源的审美设计工作流。")
    sub=parser.add_subparsers(dest="cmd",required=True)
    sub.add_parser("validate",help="核验规则库、权重和来源")
    sub.add_parser("list",help="列出适用场景")
    b=sub.add_parser("brief",help="生成设计 brief（规则驱动，不调用大模型）")
    b.add_argument("--profile",required=True);b.add_argument("--product",required=True);b.add_argument("--audience",required=True);b.add_argument("--goal",required=True);b.add_argument("--constraints",default="")
    t=sub.add_parser("template",help="生成待审计证据文件");t.add_argument("--profile",required=True)
    s=sub.add_parser("score",help="根据填报证据计算分数");s.add_argument("file");s.add_argument("--gate",action="store_true",help="仅 review_pass 退出 0，否则退出 2，可作人工审查后的 CI 门槛")
    a=parser.parse_args(argv)
    try:
        if a.cmd=="validate": out=check_library()
        elif a.cmd=="list":out=load_profiles()
        elif a.cmd=="brief":out=brief(a.profile,a.product,a.audience,a.goal,a.constraints)
        elif a.cmd=="template":out=audit_template(a.profile)
        else:out=score(json.loads(Path(a.file).read_text(encoding="utf-8")))
        print(json.dumps(out,ensure_ascii=False,indent=2))
        return 2 if a.cmd=="score" and a.gate and out["result"]!="review_pass" else 0
    except (ValueError,KeyError,OSError,TypeError) as e:
        print(f"error: {e}",file=sys.stderr);return 1
if __name__=="__main__":
    raise SystemExit(main())
