#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="166"
SKILL_SLUG="mkt-founder-personal-branding"
REPO_URL="https://github.com/vbc-official/mkt-founder-personal-branding.git"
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
  printf '  - %s: %s\n' "Hồ sơ & Thế mạnh Lãnh đạo" "Chức danh, kinh nghiệm thực chiến, lĩnh vực am hiểu sâu nhất và phong cách giao tiếp ngoài đời."
  printf '  - %s: %s\n' "Mục tiêu thương hiệu cá nhân" "Tìm khách hàng B2B, gọi vốn, tuyển dụng nhân sự giỏi hay xây uy tín chuyên gia ngành."
  printf '  - %s: %s\n' "Đối tượng người đọc mục tiêu" "Chủ doanh nghiệp SME, quản lý cấp trung, nhà đầu tư hay ứng viên."
  printf '  - %s: %s\n' "Quỹ thời gian & Tần suất" "Thời gian lãnh đạo có thể dành để phỏng vấn/duyệt bài mỗi tuần và số bài/tuần (khuyến nghị 2-4 bài)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản Định vị thương hiệu cá nhân & Mẫu tối ưu Headline, Bio/About cho LinkedIn và Facebook."
  printf '%s\n' "2. [ ] Lịch nội dung 4 tuần (12-16 bài) phân bổ theo 4 tuyến chủ đề."
  printf '%s\n' "3. [ ] Bộ câu hỏi phỏng vấn nhanh 15 phút/tuần để lấy chất liệu thật từ Lãnh đạo."
  printf '%s\n' "4. [ ] 2 bài viết mẫu hoàn chỉnh theo giọng văn tự nhiên của Lãnh đạo."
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
