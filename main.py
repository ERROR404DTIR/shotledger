#!/usr/bin/env python3
"""Summarize film production shot logs."""
import argparse,csv
from collections import defaultdict
from pathlib import Path

def summarize_shots(rows):
    scenes=defaultdict(list); errors=[]; warnings=[]; seen=set()
    for line,row in enumerate(rows,start=2):
        scene=str(row.get("scene","")).strip(); take=str(row.get("take","")).strip(); shot=str(row.get("shot","")).strip()
        if not scene or not take or not shot:
            errors.append(f"line {line}: scene, take and shot are required"); continue
        key=(scene,take,shot)
        if key in seen: errors.append(f"line {line}: duplicate scene/take/shot {scene}/{take}/{shot}")
        seen.add(key)
        for field in ("setup","lens"):
            if not str(row.get(field,"")).strip(): warnings.append(f"line {line}: {scene}/{take}/{shot} is missing {field}")
        scenes[scene].append(row)
    return {"scene_count":len(scenes),"take_count":sum(map(len,scenes.values())),"scenes":dict(scenes),"errors":errors,"warnings":warnings}

def render_report(result):
    out=["# Daily shot report","",f'Scenes: {result["scene_count"]} · Logged takes: {result["take_count"]}',""]
    for scene,rows in sorted(result["scenes"].items()):
        out += [f"## Scene {scene}",""]
        for row in rows:
            note=str(row.get("notes","")).strip() or "No continuity note"
            out.append(f'- Take {row["take"]}, shot {row["shot"]} — {row.get("setup","?")} / {row.get("lens","?")}: {note}')
        out.append("")
    for title,key in [("Data errors","errors"),("Review warnings","warnings")]:
        out += [f"## {title}",""] + ([f"- {x}" for x in result[key]] or ["- None"]) + [""]
    return "\n".join(out)

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file"); p.add_argument("--report",default="shot-report.md"); a=p.parse_args()
    try:
        with open(a.csv_file,newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
        if not rows: p.error("CSV contains no shot rows")
        result=summarize_shots(rows); Path(a.report).write_text(render_report(result),encoding="utf-8"); print(render_report(result))
    except OSError as e: p.error(str(e))
if __name__=="__main__": main()
