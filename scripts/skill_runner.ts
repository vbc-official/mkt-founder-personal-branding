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
