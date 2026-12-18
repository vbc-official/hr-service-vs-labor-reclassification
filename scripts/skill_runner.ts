import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
