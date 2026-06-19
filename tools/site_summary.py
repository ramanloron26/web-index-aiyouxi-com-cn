from datetime import datetime
import json

SITE_INVENTORY = [
    {
        "name": "爱游戏主站",
        "url": "https://web-index-aiyouxi.com.cn",
        "tags": ["游戏", "在线娱乐", "综合平台"],
        "description": "提供丰富的游戏资讯、攻略评测及玩家社区交流服务，面向全年龄段游戏爱好者。"
    },
    {
        "name": "爱游戏移动版",
        "url": "https://web-index-aiyouxi.com.cn/m",
        "tags": ["移动端", "手游", "适配"],
        "description": "专为手机和平板优化的轻量版界面，方便随时随地浏览游戏动态与活动。"
    },
    {
        "name": "爱游戏论坛",
        "url": "https://web-index-aiyouxi.com.cn/forum",
        "tags": ["社区", "讨论", "问答"],
        "description": "玩家分享心得、组队开黑、提问求助的互动版块，氛围友好活跃。"
    },
    {
        "name": "爱游戏直播",
        "url": "https://web-index-aiyouxi.com.cn/live",
        "tags": ["直播", "电竞", "实时互动"],
        "description": "汇集热门游戏主播与赛事转播，支持弹幕聊天和礼物打赏功能。"
    },
    {
        "name": "爱游戏下载中心",
        "url": "https://web-index-aiyouxi.com.cn/download",
        "tags": ["下载", "客户端", "资源"],
        "description": "提供官方安全下载渠道，涵盖PC、安卓、iOS多平台游戏客户端。"
    }
]

CORE_KEYWORDS = ["爱游戏", "游戏平台", "攻略", "社区", "直播", "手游"]

def build_site_entry(entry: dict) -> dict:
    return {
        "title": entry["name"],
        "url": entry["url"],
        "tag_list": ", ".join(entry["tags"]),
        "summary": entry["description"]
    }

def generate_summary(sites: list, keywords: list) -> str:
    lines = []
    header = f"站点摘要报告 — 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    lines.append(header)
    lines.append("=" * len(header))
    lines.append("")

    lines.append(f"核心关键词：{'、'.join(keywords)}")
    lines.append("")

    lines.append("收录站点 ({0} 个)：".format(len(sites)))
    lines.append("-" * 32)

    for idx, site in enumerate(sites, start=1):
        processed = build_site_entry(site)
        lines.append(f"{idx}. {processed['title']}")
        lines.append(f"   URL：{processed['url']}")
        lines.append(f"   标签：{processed['tag_list']}")
        lines.append(f"   说明：{processed['summary']}")
        lines.append("")

    footer = f"— 共 {len(sites)} 项，关键词覆盖 {len(keywords)} 个 —"
    lines.append(footer)

    return "\n".join(lines)

def export_summary_text(filename: str = "site_summary_output.txt") -> str:
    content = generate_summary(SITE_INVENTORY, CORE_KEYWORDS)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return filename

def export_summary_json(filename: str = "site_summary_output.json") -> str:
    data = {
        "generated_at": datetime.now().isoformat(),
        "keywords": CORE_KEYWORDS,
        "sites": [build_site_entry(s) for s in SITE_INVENTORY]
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return filename

def print_console_summary() -> None:
    summary_text = generate_summary(SITE_INVENTORY, CORE_KEYWORDS)
    print(summary_text)

if __name__ == "__main__":
    print("正在生成站点摘要...\n")
    print_console_summary()

    txt_path = export_summary_text()
    json_path = export_summary_json()

    print(f"\n文本文件已保存至：{txt_path}")
    print(f"JSON文件已保存至：{json_path}")
    print("处理完成。")