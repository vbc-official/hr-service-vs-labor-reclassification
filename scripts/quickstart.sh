#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="053"
SKILL_SLUG="hr-service-vs-labor-reclassification"
REPO_URL="https://github.com/vbc-official/hr-service-vs-labor-reclassification.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Mẫu Hợp đồng dịch vụ / CTV hiện tại" "Toàn văn hợp đồng, phụ lục công việc và cách thức nghiệm thu thanh toán."
  printf '  - %s: %s\n' "Thực tế vận hành công việc" "Lịch làm việc, chấm công, cấp phát đồng phục/email công ty, báo cáo hàng ngày, áp dụng nội quy."
  printf '  - %s: %s\n' "Cơ cấu thù lao" "Trả theo tháng cố định hay theo kết quả đầu ra/sản phẩm hoàn thành."
  printf '  - %s: %s\n' "Chứng từ thuế và thanh toán" "Khấu trừ thuế TNCN 10% vãng lai hay biểu lũy tiến, có hóa đơn hộ kinh doanh/cá nhân kinh doanh hay không."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Báo cáo ma trận chấm điểm rủi ro tái phân loại cho từng nhóm nhân sự thuê ngoài."
  printf '%s\n' "2. [ ] Danh sách các điều khoản cần xóa bỏ hoặc sửa đổi trong mẫu Hợp đồng dịch vụ/CTV."
  printf '%s\n' "3. [ ] Lộ trình chuyển đổi sang HĐLĐ cho các trường hợp rủi ro cao kèm dự toán chi phí BHXH."
  printf '%s\n' "4. [ ] Bộ mẫu Hợp đồng dịch vụ chuẩn pháp lý kèm Biên bản nghiệm thu kết quả công việc."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
