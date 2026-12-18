#!/usr/bin/env python3
"""Python runner and input validator for hr-service-vs-labor-reclassification."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "053",
  "slug": "hr-service-vs-labor-reclassification",
  "title": "Rà soát phân biệt Hợp đồng dịch vụ/CTV và HĐLĐ tránh truy thu BHXH",
  "description": "Đánh giá rủi ro pháp lý, phân biệt bản chất Hợp đồng dịch vụ, Hợp đồng cộng tác viên (CTV), Hợp đồng khoán việc với Hợp đồng lao động để phòng tránh nguy cơ bị thanh tra lao động, BHXH và thuế tái phân loại, truy thu và xử phạt.",
  "category": "Nhân sự, Lao động, Lương & BHXH 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Mẫu Hợp đồng dịch vụ / CTV hiện tại",
      "detail": "Toàn văn hợp đồng, phụ lục công việc và cách thức nghiệm thu thanh toán."
    },
    {
      "field": "Thực tế vận hành công việc",
      "detail": "Lịch làm việc, chấm công, cấp phát đồng phục/email công ty, báo cáo hàng ngày, áp dụng nội quy."
    },
    {
      "field": "Cơ cấu thù lao",
      "detail": "Trả theo tháng cố định hay theo kết quả đầu ra/sản phẩm hoàn thành."
    },
    {
      "field": "Chứng từ thuế và thanh toán",
      "detail": "Khấu trừ thuế TNCN 10% vãng lai hay biểu lũy tiến, có hóa đơn hộ kinh doanh/cá nhân kinh doanh hay không."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra 3 dấu hiệu nhận diện HĐLĐ theo Điều 13 BLLĐ",
      "actions": [
        "Dấu hiệu 1 - Việc làm: Có giao đầu việc cụ thể hay phân công nhiệm vụ thường xuyên theo vị trí chức danh.",
        "Dấu hiệu 2 - Tiền lương: Trả thù lao định kỳ hàng tháng giống lương hay trả theo kết quả nghiệm thu dịch vụ.",
        "Dấu hiệu 3 - Quản lý, điều hành, giám sát: Có bắt buộc chấm công, tuân thủ nội quy lao động, xin phép nghỉ, chịu kỷ luật hay không."
      ]
    },
    {
      "stepTitle": "Chấm điểm mức độ rủi ro tái phân loại (Red Flags)",
      "actions": [
        "Rà soát các từ ngữ nhạy cảm trong hợp đồng CTV/dịch vụ như 'nhân viên', 'lương cơ bản', 'chấm công', 'nghỉ phép', 'thử việc', 'sa thải'.",
        "Kiểm tra thực tế cấp tài khoản nội bộ, thẻ nhân viên, đồng phục, bảo hiểm tai nạn hoặc tham gia du lịch công ty như nhân viên chính thức."
      ]
    },
    {
      "stepTitle": "Tính toán mức độ phơi nhiễm tài chính nếu bị truy thu",
      "actions": [
        "Ước tính số tiền truy thu BHXH, BHYT, BHTN, kinh phí công đoàn 2% cho toàn bộ thời gian làm việc thực tế.",
        "Cộng thêm tiền lãi chậm đóng BHXH và nguy cơ bị chuyển từ khấu trừ thuế 10% sang tính lại theo biểu lũy tiến."
      ]
    },
    {
      "stepTitle": "Đề xuất phương án khắc phục và chuyển đổi",
      "actions": [
        "Nhóm rủi ro cao (thực chất là nhân viên làm việc cố định dưới sự điều hành): chuyển sang ký HĐLĐ và đóng BHXH đầy đủ.",
        "Nhóm dịch vụ thực chất: sửa lại hợp đồng theo hướng giao khoán kết quả đầu ra (deliverables), nghiệm thu theo biên bản bàn giao sản phẩm, không chấm công và không áp dụng nội quy lao động."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa quy trình quản lý CTV/Nhà thầu độc lập",
      "actions": [
        "Thiết lập bộ tiêu chí tuyển chọn và nghiệm thu riêng cho CTV/Freelancer tách biệt hoàn toàn với quy trình HR nội bộ.",
        "Lưu trữ đầy đủ biên bản nghiệm thu kết quả, hóa đơn/chứng từ khấu trừ thuế TNCN 10% theo từng lần chi trả."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 'Bản chất quyết định hình thức' (Điều 13 BLLĐ 2019): Hợp đồng tên là 'Dịch vụ' hoặc 'CTV' nhưng có trả công + có sự quản lý, điều hành, giám sát thì vẫn bị kết luận là HĐLĐ.",
    "Ngưỡng khấu trừ thuế TNCN vãng lai: Cá nhân không ký HĐLĐ (hoặc HĐLĐ dưới 03 tháng) có thu nhập từ 2.000.000 đồng/lần trở lên phải khấu trừ 10% thuế TNCN trước khi chi trả.",
    "Chỉ ký Hợp đồng dịch vụ an toàn khi bên cung ứng tự chủ thời gian, địa điểm, phương tiện làm việc và chịu trách nhiệm về kết quả đầu ra cuối cùng."
  ],
  "pitfalls": [
    "Nghĩ rằng chỉ cần ghi tên 'Hợp đồng cộng tác viên' và khấu trừ 10% thuế TNCN là không phải đóng BHXH.",
    "Bắt CTV chấm công vân tay 8 tiếng/ngày, xin phép nghỉ ốm qua hệ thống HR nhưng vẫn ký hợp đồng dịch vụ.",
    "Ký hợp đồng thời vụ dưới 1 tháng liên tục nhiều lần nối tiếp nhau cho cùng một người để né đóng BHXH."
  ],
  "checklist": [
    "Báo cáo ma trận chấm điểm rủi ro tái phân loại cho từng nhóm nhân sự thuê ngoài.",
    "Danh sách các điều khoản cần xóa bỏ hoặc sửa đổi trong mẫu Hợp đồng dịch vụ/CTV.",
    "Lộ trình chuyển đổi sang HĐLĐ cho các trường hợp rủi ro cao kèm dự toán chi phí BHXH.",
    "Bộ mẫu Hợp đồng dịch vụ chuẩn pháp lý kèm Biên bản nghiệm thu kết quả công việc."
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
