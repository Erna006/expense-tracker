from __future__ import annotations

from abc import ABC, abstractmethod


class ReportStrategy(ABC):
    @abstractmethod
    def render(self, by_category: dict[str, float], total: float) -> str:
        """Render aggregated expense data into a formatted string."""


class TextReportStrategy(ReportStrategy):
    def render(self, by_category: dict[str, float], total: float) -> str:
        lines = [f"Total: {total:.2f}"]
        for cat, val in sorted(by_category.items()):
            lines.append(f"- {cat}: {val:.2f}")
        return "\n".join(lines)


class CsvReportStrategy(ReportStrategy):
    def render(self, by_category: dict[str, float], total: float) -> str:
        lines = ["category,amount"]
        for cat, val in sorted(by_category.items()):
            lines.append(f"{cat},{val:.2f}")
        lines.append(f"TOTAL,{total:.2f}")
        return "\n".join(lines)


class MarkdownReportStrategy(ReportStrategy):
    def render(self, by_category: dict[str, float], total: float) -> str:
        lines = ["| Category | Amount |", "| --- | --- |"]
        for cat, val in sorted(by_category.items()):
            lines.append(f"| {cat} | {val:.2f} |")
        lines.append(f"| **TOTAL** | **{total:.2f}** |")
        return "\n".join(lines)


STRATEGIES: dict[str, ReportStrategy] = {
    "text": TextReportStrategy(),
    "csv": CsvReportStrategy(),
    "markdown": MarkdownReportStrategy(),
}


def get_report_strategy(fmt: str) -> ReportStrategy:
    strategy = STRATEGIES.get(fmt)
    if strategy is None:
        raise ValueError(f"Unsupported format: {fmt}")
    return strategy
