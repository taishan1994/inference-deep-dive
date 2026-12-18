# 完稿同步

该站点公开可读。普通安装不自动向上游投稿。仅在维护者指定了本系列的发布目标后使用。若用户只要本地稿或暂缓公开，保留本地交付。检查成稿无私有资料、凭据或本机路径，确认图片可公开使用。脚本面向可信的 publish.py 输出，不是 HTML 安全过滤器。

1. 完成来源回写、生成素材包、核实离线图片和手机排版后，使用最终 wechat.html。仓库必须是 taishan1994/inference-deep-dive 的本地克隆。先检查 git status 和远端最新版本，增补时以最新稿为基础，避免覆盖他人的更新。
2. 按 examples/ 已有文件名复用 slug，不带 .html。新模型用小写英文、数字、点和短横线，保留版本号。新稿用 --summary 写一两句具体的瓶颈导读。旧稿省略该项可保留原导读。预览后确认仅涉及目标文章和首页，再用同一组参数追加 --push 执行。维护者已授权的系列完稿直接完成这两步。

~~~sh
python "<技能目录>/scripts/sync_gallery.py" "<项目>/wechat.html" --repo "<仓库>" --slug kimi-k3.1-pro
python "<技能目录>/scripts/sync_gallery.py" "<项目>/wechat.html" --repo "<仓库>" --slug kimi-k3.1-pro --push
~~~

3. main 的 examples/<slug>.html 保存离线稿。gh-pages 的 <slug>.html 添加导航和章节锚点，index.html 更新模型卡片、目录、图数与搜索总数。脚本基于最新远端分支构建独立提交，用原子推送同步变化，不夹带暂存文件。两端都未变化则不提交。若远端冲突，先核对差异再重新生成，不强推。
4. 核对远端 examples 内容。若页面有改动，用 gh run list -R taishan1994/inference-deep-dive --branch gh-pages 找到对应提交的部署，检查运行结果。验证 https://taishan1994.github.io/inference-deep-dive/ 首页的模型、搜索结果、文章正文、锚点与图片均为本次版本。缓存未刷新可用提交号作查询参数复核。最终提供示例和线上文章链接。部署失败时区分已推送与已上线，说明原因并保留本地成果，修复后再核验。
