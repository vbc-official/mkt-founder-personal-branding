#!/usr/bin/env python3
"""Python runner and input validator for mkt-founder-personal-branding."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "166",
  "slug": "mkt-founder-personal-branding",
  "title": "Xây dựng Thương hiệu cá nhân Lãnh đạo/Founder trên LinkedIn và Facebook",
  "description": "Hoạch định chiến lược định vị, tuyến nội dung và lịch đăng bài xây dựng thương hiệu cá nhân cho CEO/Founder/Chuyên gia trên LinkedIn và Facebook cá nhân nhằm thu hút đối tác B2B, nhân tài và khách hàng tin cậy.",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Hồ sơ & Thế mạnh Lãnh đạo",
      "detail": "Chức danh, kinh nghiệm thực chiến, lĩnh vực am hiểu sâu nhất và phong cách giao tiếp ngoài đời."
    },
    {
      "field": "Mục tiêu thương hiệu cá nhân",
      "detail": "Tìm khách hàng B2B, gọi vốn, tuyển dụng nhân sự giỏi hay xây uy tín chuyên gia ngành."
    },
    {
      "field": "Đối tượng người đọc mục tiêu",
      "detail": "Chủ doanh nghiệp SME, quản lý cấp trung, nhà đầu tư hay ứng viên."
    },
    {
      "field": "Quỹ thời gian & Tần suất",
      "detail": "Thời gian lãnh đạo có thể dành để phỏng vấn/duyệt bài mỗi tuần và số bài/tuần (khuyến nghị 2-4 bài)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định Định vị Chuyên gia (Personal Positioning) và Tối ưu Profile",
      "actions": [
        "Định vị rõ 1-2 chủ đề lõi gắn liền với tên tuổi lãnh đạo (ví dụ: 'Vận hành chuỗi bán lẻ thực chiến' hoặc 'Ứng dụng AI cho SME').",
        "Tối ưu trang cá nhân LinkedIn/Facebook: Ảnh đại diện chuyên nghiệp rõ mặt, Ảnh bìa thể hiện giá trị doanh nghiệp, Headline nêu rõ 'Giúp ai giải quyết vấn đề gì'."
      ]
    },
    {
      "stepTitle": "Thiết lập 4 Tuyến nội dung đặc trưng của Lãnh đạo",
      "actions": [
        "Chia 4 nhóm bài: (1) Bài học điều hành & Thất bại thật (Vulnerability + Lesson), (2) Phân tích xu hướng/Quan điểm ngành (Thought Leadership), (3) Hậu trường đội ngũ & Văn hóa công ty (Employer Branding), (4) Case study giải pháp khách hàng (Soft Selling).",
        "Phân bổ tỷ lệ đăng xen kẽ hợp lý trong tuần để tránh việc trang cá nhân bị một màu hoặc quá nặng tính quảng cáo."
      ]
    },
    {
      "stepTitle": "Thiết lập Quy trình Phỏng vấn khai thác chất liệu (Ghostwriting Workflow)",
      "actions": [
        "Tạo bộ 5 câu hỏi phỏng vấn nhanh 15 phút mỗi tuần để khai thác câu chuyện thật, giọng văn thật của Founder thay vì tự bịa nội dung.",
        "Giữ nguyên các từ ngữ cửa miệng, cách lập luận đặc trưng của lãnh đạo để bài viết có hồn và nhất quán với con người thật."
      ]
    },
    {
      "stepTitle": "Viết bài chuẩn cấu trúc Social Reading và Tối ưu thuật toán",
      "actions": [
        "Viết 2 dòng đầu (See More Hook) đủ sắc bén để người đọc bấm xem tiếp; trình bày thoáng, mỗi ý 1-2 dòng.",
        "Nếu cần dẫn link website/tài liệu, đặt link ở phần Bình luận đầu tiên hoặc kêu gọi nhắn tin thay vì dán thẳng vào bài viết."
      ]
    },
    {
      "stepTitle": "Chiến lược Tương tác chủ động (Outbound Networking)",
      "actions": [
        "Dành 15 phút/ngày bình luận có chiều sâu (không bình luận 'Hay quá') dưới bài viết của các đối tác, khách hàng mục tiêu và chuyên gia cùng ngành.",
        "Theo dõi chỉ số: Lượt xem hồ sơ (Profile Views), Lời mời kết nối đúng tệp và Tin nhắn trao đổi công việc."
      ]
    }
  ],
  "rules": [
    "Tỷ lệ Vàng Nội dung Lãnh đạo: 80% chia sẻ giá trị, quan điểm, hậu trường thật - 20% nhắc đến sản phẩm/dịch vụ hoặc tuyển dụng.",
    "Quy tắc 'Đừng dạy đời, hãy kể trải nghiệm': Thay vì viết 'Lãnh đạo giỏi phải biết lắng nghe', hãy viết 'Tuần trước tôi suýt mất một nhân sự giỏi vì đã cắt ngang lời bạn ấy trong cuộc họp...'.",
    "Quy tắc An toàn phát ngôn: Tránh tranh luận chính trị, tôn giáo nhạy cảm hoặc chê bai đích danh đối thủ làm giảm tầm vóc lãnh đạo."
  ],
  "pitfalls": [
    "Thuê người viết bài văn phong sáo rỗng kiểu sách giáo khoa hoặc copy lại các câu triết lý mạng ai cũng biết.",
    "Đăng liên tục bài bán hàng/khen công ty mình khiến bạn bè và đối tác hủy theo dõi.",
    "Bỏ bê việc trả lời bình luận dưới bài đăng của chính mình, làm mất cơ hội kết nối tự nhiên."
  ],
  "checklist": [
    "Bản Định vị thương hiệu cá nhân & Mẫu tối ưu Headline, Bio/About cho LinkedIn và Facebook.",
    "Lịch nội dung 4 tuần (12-16 bài) phân bổ theo 4 tuyến chủ đề.",
    "Bộ câu hỏi phỏng vấn nhanh 15 phút/tuần để lấy chất liệu thật từ Lãnh đạo.",
    "2 bài viết mẫu hoàn chỉnh theo giọng văn tự nhiên của Lãnh đạo."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
