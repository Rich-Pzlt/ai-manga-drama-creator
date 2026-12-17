"""M2 镜头生成接口骨架（不花钱版）。

设计目标：选定视频生成 provider 之前，先把流水线形状定死——
分镜提示词 → 带参考图提交 → 预算护栏 → 抽帧验收 → 不合格单镜重跑。
真实 provider（Vidu / Seedance）只需实现 VideoProvider.submit 一个方法，
Key 从环境变量读，绝不进代码、不进仓库。
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import Protocol


@dataclass
class ShotRequest:
    shot_id: str
    prompt_zh: str
    prompt_en: str
    negative: str
    reference_image: str          # 角色参考图路径（本地文件，提交时上传）
    ratio: str = "16:9"           # 已定横屏；参数钉死，不让参考图带偏画幅
    duration_s: int = 10
    resolution: str = "720p"      # 只写模型真支持的档位

    def validate(self) -> None:
        if self.ratio != "16:9":
            raise ValueError(f"{self.shot_id}: 画幅须钉死 16:9，收到 {self.ratio}")
        if not (3 <= self.duration_s <= 16):
            raise ValueError(f"{self.shot_id}: 时长 {self.duration_s}s 超出 3-16s")
        if self.resolution != "720p":
            raise ValueError(
                f"{self.shot_id}: 骨架阶段成本估算只覆盖 720p，收到 {self.resolution}")
        if not self.reference_image:
            raise ValueError(f"{self.shot_id}: 缺角色参考图，一致性无从锁定")
        if not self.prompt_en.strip():
            raise ValueError(f"{self.shot_id}: 英文提示词为空")


@dataclass
class ShotResult:
    shot_id: str
    status: str                   # succeeded / failed / dry_run
    video_path: str | None = None
    actual_cost: float | None = None   # 以 provider 返回的实际扣费回填
    currency: str = ""
    attempts: int = 1
    acceptance: dict = field(default_factory=dict)  # 五项验收，见 ACCEPTANCE_KEYS


# 小样五项验收（来自《入宗门》v2 实测教训）
ACCEPTANCE_KEYS = ("robe_color_stable", "subject_scale_ok",
                   "no_pseudo_text", "ratio_kept", "cost_recorded")


class VideoProvider(Protocol):
    name: str
    currency: str
    def estimate_cost(self, req: ShotRequest) -> float: ...
    def submit(self, req: ShotRequest) -> ShotResult: ...


class MockProvider:
    """干跑 provider：不联网、不花钱，只验证流水线形状。"""
    name, currency = "mock", "USD"
    def estimate_cost(self, req): return 0.0
    def submit(self, req):
        return ShotResult(req.shot_id, "dry_run", currency=self.currency,
                          actual_cost=0.0)


class ViduProvider:
    """Vidu Q3 Turbo 参考图生视频（待选型后接真实 HTTP）。
    官方价（2026-12-16 查）：720p 10 credits/秒，1 credit=0.005 USD，错峰半价。"""
    name, currency = "vidu-q3-turbo", "USD"
    def __init__(self, off_peak: bool = False):
        self.off_peak = off_peak
        self.api_key = os.environ.get("VIDU_API_KEY")  # 安全录入后注入，不写死
    def estimate_cost(self, req):
        credits_per_s = 5 if self.off_peak else 10   # 720p
        return credits_per_s * 0.005 * req.duration_s
    def submit(self, req):
        raise NotImplementedError("等选型 + Key 安全录入后再接真实提交")


class SeedanceProvider:
    """火山方舟 Seedance（待选型）。token 计费，估算用第三方折算约 0.99 元/秒（720p 2.0 版），
    非官方锁定价，实际以 API 返回 usage 回填。"""
    name, currency = "seedance-2.0", "CNY"
    def __init__(self):
        self.api_key = os.environ.get("ARK_API_KEY")
    def estimate_cost(self, req):
        return 0.99 * req.duration_s
    def submit(self, req):
        raise NotImplementedError("等选型 + Key 安全录入后再接真实提交")


class BudgetGuard:
    """预算封顶：提交前估算累计，超封顶直接拦下，不先斩后奏。"""
    def __init__(self, cap: float):
        self.cap, self.spent_estimate = cap, 0.0
    def check(self, provider, req) -> float:
        est = provider.estimate_cost(req)
        if self.spent_estimate + est > self.cap:
            raise RuntimeError(
                f"预算护栏拦截：已估算 {self.spent_estimate:.2f} + 本镜 {est:.2f} "
                f"> 封顶 {self.cap:.2f} {provider.currency}")
        self.spent_estimate += est
        return est


def run_shots(provider, shots: list[ShotRequest], budget_cap: float,
              max_retries_per_shot: int = 1) -> list[ShotResult]:
    """逐镜提交；失败只重跑该镜（默认最多 1 次，与小样预算口径一致）。"""
    guard = BudgetGuard(budget_cap)
    results = []
    for req in shots:
        req.validate()
        guard.check(provider, req)
        result = provider.submit(req)
        attempts = 1
        while result.status == "failed" and attempts <= max_retries_per_shot:
            guard.check(provider, req)   # 重跑也过护栏
            result = provider.submit(req)
            attempts += 1
        result.attempts = attempts
        result.acceptance = {k: None for k in ACCEPTANCE_KEYS}  # 待抽帧后填
        results.append(result)
    return results
