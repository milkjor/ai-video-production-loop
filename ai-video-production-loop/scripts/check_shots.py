"""Validate a single-track shot plan. Times are decimal seconds."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


def seconds(value):
    try:
        number = Decimal(value)
    except (InvalidOperation, TypeError):
        raise SystemExit(f"秒数无效 {value!r}")
    if not number.is_finite():
        raise SystemExit("秒数必须是有限数")
    return number


def check(path, duration, delivery):
    if duration <= 0:
        raise SystemExit("总时长应为正数")
    seen = set()
    end = Decimal(0)
    pending = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        required = "镜号 开始秒 结束秒 可见动作 接点 风险 通过标准 状态 版本路径".split()
        if not set(required).issubset(rows.fieldnames or []):
            raise SystemExit("表头缺失，请参照 assets/shots.csv")
        for row in rows:
            if None in row or any(not (row[k] or "").strip() for k in required[:-1]):
                raise SystemExit(f"第 {rows.line_num} 行字段缺失或错列")
            shot = row["镜号"].strip()
            if shot in seen:
                raise SystemExit(f"重复镜号 {shot}")
            seen.add(shot)
            start, stop = seconds(row["开始秒"]), seconds(row["结束秒"])
            if start != end or stop <= start:
                raise SystemExit(f"{shot} 应从 {end} 秒连续开始且时长为正")
            end = stop
            if row["状态"].strip() != "通过" or not (row["版本路径"] or "").strip():
                pending.append(shot)
    if end != duration:
        raise SystemExit(f"主轨 {end} 秒，目标 {duration} 秒")
    print(f"{len(seen)} 镜，主轨连续，总长 {end} 秒")
    if pending:
        print("待通过或缺版本路径", "、".join(pending))
        if delivery:
            raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("duration", type=seconds)
    parser.add_argument("--delivery", action="store_true")
    args = parser.parse_args()
    check(args.table, args.duration, args.delivery)
