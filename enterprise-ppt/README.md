# 企业风 PPT V3.0

在支持本地技能的环境中，将整个 enterprise-ppt 目录放在与 ppt-master 同一层的技能目录。重新加载后可明确调用「用 enterprise-ppt 做 5 页智驾成果汇报，面向管理层」。本包只含企业风增量，需配套 [ppt-master](https://github.com/hugohe3/ppt-master)（实测 7.1.0）。在能发现本技能的宿主中可直接从本包 SKILL.md 启动，不要求覆盖上游入口或改全局设置。

依赖 Python 3.10+、Pillow、PyMuPDF、lxml、LibreOffice Impress 的 soffice 命令和中文字体。缩略图及双页对照使用可选 ImageMagick montage。中文字体修复还需 fontconfig 的 fc-match。按 ppt-master 自身文档配置主流程依赖。

- SKILL.md 规定七个阶段、默认值和用户约束。
- references/direction.md 将具体设计决策、七阶段、九维度及返工动作对应起来。
- references/design.md 提炼六类参考画面与排版标尺。
- references/run.md 包含可复用 JSON 示例、命令、兼容说明、检查范围和中文缺字处理。
- scripts/editorial.py 是统一命令入口。scripts/art_review.py 提供艺术方向记录及可量化的检查。scripts/cjk.py 用于单字体中文导出副本的修复。

V2 项目保留旧稿，在副本中使用 --legacy 诊断，迁移方式见 run.md。V3 新项目从 brief 开始。审美与事实仍需查看原始资料和成稿作判断。无需上传历史项目、示例图片或用户资料。
