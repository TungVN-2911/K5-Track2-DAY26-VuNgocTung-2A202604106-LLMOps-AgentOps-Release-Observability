# Báo cáo cá nhân · Day26 Release gate — VuNgocTung-2A202604106

> Số liệu trong báo cáo lấy từ các report do CLI sinh ra; ảnh minh chứng được lưu trong `submission/evidence/`.

## 1. Thông tin

- Họ tên: Vu Ngoc Tung
- MSSV: 2A202604106
- Email: vungoctung098@gmail.com
- Link repository: https://github.com/TungVN-2911/K5-Track2-DAY26-VuNgocTung-2A202604106-LLMOps-AgentOps-Release-Observability
- Dataset version (main): `ds-5d9db1d311`
- Dataset version (peak): `ds-2c2470e235`
- Hệ điều hành / Python: Windows / Python 3.12.10

## 2. CP1 — Trace agent ADK

- Example 1 — tool `say_hello`: [trace `8caaccde006e323168162aa61cd14a31`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/8caaccde006e323168162aa61cd14a31).
- Example 2 — named trace `hello-agent-request`: [trace `fdd31a664cdb6929b59aea958b17beaf`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/fdd31a664cdb6929b59aea958b17beaf); code gắn tags `google-adk`, `cookbook` và metadata `example=named-trace`.
- Example 3 — pipeline `researcher -> writer`: [trace `26b347cb3b5b6ab424e0883f8e2addc7`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/26b347cb3b5b6ab424e0883f8e2addc7); trace có span riêng cho researcher và writer.
- Example 4 — score phản hồi: [trace `1dab969b790be69f457ae608a95dde72`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/1dab969b790be69f457ae608a95dde72); score `user-feedback=1`, kiểu NUMERIC, comment `The answer was helpful.`
- Ảnh minh chứng: [Example 1 — tool span](../../submission/evidence/cp1-trace-example1.png), [Example 2 — tên, tags và metadata](../../submission/evidence/cp1-trace-named.png), [Example 3 — pipeline spans](../../submission/evidence/cp1-trace-pipeline.png), [Example 4 — score](../../submission/evidence/cp1-trace-score.png).
- Vì sao Example 2 dùng `run_async()`: giữ OTel context qua quá trình chạy bất đồng bộ của ADK, để `propagate_attributes` gắn trace name, tags và metadata đúng vào trace.

## 3. CP2 — Release unit và baseline

- Digest v1: `sha256:417e8368e80dc27a`.
- Digest gồm các trường pinned `model`, `params`, `prompt`, `tools`; không gồm tên, description hay commit message vì đó là metadata mô tả, không quyết định hành vi.
- Report baseline: `submission/reports/eval-v1-417e8368.json`.
- Dataset: `ds-5d9db1d311`, 20 ticket, judge coverage 100%.
- Metric baseline v1:

| Metric | v1 |
|---|---:|
| Score | 68.3% |
| Category accuracy | 95.0% |
| Priority accuracy | 40.0% |
| Escalate accuracy | 70.0% |
| JSON valid | 100.0% |
| Tool error | 0.0% |
| p95 latency | 1071 ms |
| Cost/item | $0.000064 |

- Field yếu nhất là `priority` (40.0%). Hai ví dụ:
  - T002: [trace `a9d6e17c5fa6a5eafe001e72b6625a24`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/a9d6e17c5fa6a5eafe001e72b6625a24); output P3, gold P2.
  - T003: [trace `a6975ac1189f6ce5db95345e5c85c412`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/a6975ac1189f6ce5db95345e5c85c412); output P3, gold P1.
- Ảnh lọc Langfuse theo version v1: [cp2-langfuse-filter-v1.png](../../submission/evidence/cp2-langfuse-filter-v1.png).
- Nếu sửa file v1 sau khi đăng ký, digest của file sẽ khác digest trong registry; CLI từ chối eval version đó. Đây là hành vi đúng vì version phải đại diện cho cấu hình bất biến, có thể kiểm toán và rollback chính xác.

## 4. CP3 — Eval gate

- Lần INCONCLUSIVE: so baseline đầy đủ với `submission/reports/eval-v1-limit10.json` (n=10). Gate trả `INCONCLUSIVE` vì candidate có ít hơn `min_samples=15`; report gate ở `submission/reports/gate-inconclusive.json`.
- Lần thử scratch: `scratch/v1-temp.yaml`, temperature 0.3. Gate trả PASS; metric không đổi so với baseline trên bộ dữ liệu này. Report ở `submission/reports/eval-v1-temp-f7493185.json` và `submission/reports/gate-scratch-temp.json`.
- `INCONCLUSIVE` nghĩa là chưa đủ bằng chứng; `FAIL` nghĩa là đã đủ bằng chứng nhưng có check không đạt. Không thể xem INCONCLUSIVE là PASS vì chưa chứng minh candidate đáp ứng policy.
- `score_drop` so với production baseline để bắt regression tương đối, kể cả khi candidate vẫn vượt một ngưỡng tuyệt đối.

## 5. CP4 — Candidate và phát hành

- v2 bổ sung luật định nghĩa P1/P2/P3, quy tắc escalate và ví dụ JSON. Thay đổi nhắm vào `priority`, field yếu nhất ở CP2.
- Report v2: `submission/reports/eval-v2-c45fb9de.json`.

| Metric | v1 | v2 |
|---|---:|---:|
| Score | 68.3% | 96.7% |
| Category accuracy | 95.0% | 100.0% |
| Priority accuracy | 40.0% | 90.0% |
| Escalate accuracy | 70.0% | 100.0% |
| JSON valid | 100.0% | 100.0% |
| Tool error | 0.0% | 0.0% |
| p95 latency | 1071 ms | 1124 ms |
| Cost/item | $0.000064 | $0.000084 |

- Score tăng 28.34 điểm phần trăm; p95 tăng 4.93% (ratio 1.0493, dưới 1.3); cost tăng 31.25% (ratio 1.3125, dưới 2.0).
- Traced release `paused`: `rel-40aefd88c3`; coverage 80% ở baseline và candidate, dưới ngưỡng 90%. Evidence: `submission/reports/rel-40aefd88c3-{baseline,candidate,gate}.json`.
- Traced release `promoted`: `rel-a6fad313a4`; gate PASS. Evidence: `submission/reports/rel-a6fad313a4-{baseline,candidate,gate}.json`.
- PR v2: [#1 — Day26: implement release gate lab](https://github.com/TungVN-2911/K5-Track2-DAY26-VuNgocTung-2A202604106-LLMOps-AgentOps-Release-Observability/pull/1); check `eval-gate` xanh. Ảnh: [cp4-pr-green.png](../../submission/evidence/cp4-pr-green.png).
- So sánh cùng ticket T002: v1 [trace `a9d6e17c5fa6a5eafe001e72b6625a24`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/a9d6e17c5fa6a5eafe001e72b6625a24) dự đoán P3 sai; v2 [trace `a16ccc950ee5fff371d0f6573e34b7d2`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/a16ccc950ee5fff371d0f6573e34b7d2) dự đoán P2 đúng. Ảnh so sánh: [cp4-trace-v1-vs-v2.png](../../submission/evidence/cp4-trace-v1-vs-v2.png).

## 6. CP5 — Báo cáo sự cố hotfix

- Timeline (GMT+7):
  - 15:11:19 — release `rel-31f72394d8` bị BLOCKED.
  - 15:11:26 — release `rel-d6d783d24e` được OVERRIDE-PROMOTED theo ticket `INC-20261212-02`.
  - 15:11:26–15:11:34 — eval production cho thấy regression; sau đó rollback `rel-c598492a97` đưa production về v2.
- Hotfix thay đổi tool schema từ `order_id` sang `orderId`, trong khi backend vẫn yêu cầu `order_id`. Diff: chỉ trường pinned `tools` thay đổi.
- Chuỗi bằng chứng:
  - T002 [trace `1211eefb4842518150bb6a2fd038100d`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/1211eefb4842518150bb6a2fd038100d): tool error; T003 [trace `dec565bccc3c170be7f0d5d8e5965e0c`](https://cloud.langfuse.com/project/cmxk494t0044ead0jdk0qs0e6/traces/dec565bccc3c170be7f0d5d8e5965e0c): tool error.
  - `tool_error_rate=100%`, vượt ngưỡng tuyệt đối 5%.
  - Score giảm từ 96.7% xuống 88.3% (`score_drop=0.083334`, vượt 0.02); p95 tăng từ 1124 ms lên 2144 ms (`ratio=1.9078`, vượt 1.3).
  - Reports: `submission/reports/rel-31f72394d8-{candidate,gate}.json` và `submission/reports/eval-v3-hotfix-380799e7.json`.
- Nếu policy chỉ có ngưỡng tuyệt đối, lỗi này vẫn bị bắt: `tool_error_rate=1.0 > 0.05`. So sánh baseline tương đối còn bắt thêm score drop và latency.
- Override dùng reason khẩn cấp có ghi rõ theo dõi và rollback, ticket `INC-20261212-02`. Override nên giới hạn theo role, lý do, ticket, thời hạn và hậu kiểm.
- Rollback: `python src/run.py rollback --to-version 2 --reason "..." --ticket INC-20261212-02`. Audit ghi override lúc 15:11:26 và rollback lúc 15:11:34; thao tác chỉ dời nhãn về version đã đăng ký, không cần build/deploy lại code.
- Phòng ngừa: kiểm tra tương thích tool schema với backend (`order_id`), giữ contract test cho tool, và chặn release nếu tool error vượt ngưỡng.
- PR hotfix: [#2 — reject personalized hotfix regression](https://github.com/TungVN-2911/K5-Track2-DAY26-VuNgocTung-2A202604106-LLMOps-AgentOps-Release-Observability/pull/2); check `eval-gate` đỏ như kỳ vọng, không merge. Ảnh: [cp5-pr-red.png](../../submission/evidence/cp5-pr-red.png).
- Ảnh hai trace hotfix: [T002 — tool error](../../submission/evidence/cp5-trace-hotfix-1.png) và [T003 — tool error](../../submission/evidence/cp5-trace-hotfix-2.png).
- Production cuối: v2, digest `sha256:c45fb9de7bc44b38`.

## 7. Bonus

- B1 — Canary: `tests/test_my_canary.py` kiểm tra assignment không đổi khi tỷ lệ canary thay đổi và abort chỉ đưa session mới về stable, đồng thời trả các session canary để drain. Hash ổn định một mình chưa đủ nếu mỗi lượt lại so bucket với tỷ lệ hiện tại; cần lưu assignment theo session.
- B2 — Drift: PSI = 0.7347 (`drift`). Tỷ lệ category giao_tre tăng 30.0% → 57.5%, hang_hong giảm 30.0% → 5.0%. Trên peak, score v2 là 91.7% so với 96.7% trên main; category accuracy giảm 100% → 85%, priority 90% → 95%, escalate 100% → 95%. Ngưỡng hiện dùng: stable <0.1, watch 0.1–0.2, drift >0.2; nên theo dõi qua nhiều cửa sổ dữ liệu và tránh cảnh báo từ mẫu quá nhỏ.

## 8. Khó khăn và cách xử lý

- Langfuse ban đầu trả 403 do API key thiếu `project:read`; cập nhật key đúng project/quyền thì xác thực và gửi trace thành công.
- Langfuse Cloud đã gỡ endpoint đọc trace API v3 từ 2026-11-16; dùng endpoint observations v2 để tra thông tin trace.
- Ảnh minh chứng cho CP1, CP2, CP4 và CP5 đã được lưu trong `submission/evidence/`; các trace ID tương ứng được ghi ở từng checkpoint.

## 9. Tự đánh giá

- Test: `python -m pytest -q` — 13 passed.
- Điểm tự chấm C1–C6: C1–C5 có code, kết quả chạy và ảnh minh chứng; C6 có báo cáo, evidence và thông tin liên hệ. PR hotfix giữ mở, không merge theo yêu cầu lab.
- Điều học được nhiều nhất: release phải gắn với bundle digest bất biến; promotion và rollback là thao tác có audit trên registry, còn gate cần phân biệt thiếu bằng chứng với regression thực sự.

## 10. Tài liệu tham khảo

- Tài liệu lab: `README.md`, `CHECKPOINTS.md`, `RULES.md`, `RUBRIC.md`, `SUBMISSION.md`.
- Công cụ AI: GitHub Copilot, dùng để hỗ trợ triển khai TODO, kiểm tra test và diễn giải kết quả; toàn bộ số liệu được chạy từ bộ dữ liệu theo MSSV của mình.
