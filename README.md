<p align="center">
  <img alt="TTML 修改" src="assets/banner-v3.svg" width="860">
</p>

<p align="center">在浏览器里给同步歌词加注音、做翻译、简繁互转，改完导出 TTML 或嵌回歌曲。<br>不用安装、不用注册，文件只在本机处理。</p>

<p align="center">
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="在线使用" src="assets/buttons/ttml-v3.svg" width="109" height="32"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/latest"><img alt="下载最新版" src="assets/buttons/release-v3.svg" width="115" height="32"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/tag/v3.0.1"><img alt="当前版本 v3.0.1" src="assets/buttons/version-v301.svg" width="88" height="32"></a>
</p>

<p align="center"><sub>GitHub Pages 为最新版 v3.0.1；EdgeOne 暂时是旧版。第一次用先看<a href="https://zjbenjamin.github.io/ttml-xiu-gai/notice.html">使用须知</a>。</sub></p>

## // 能做什么

|  |  |
|---|---|
| **注音** | 自动分词、逐词对齐原文时间分段；识别哪种语言就用哪种读音，不串语言 |
| **翻译** | 整行理解后再译，不拼贴；背景歌词也翻，译文不带括号 |
| **载入** | 歌曲文件置顶，自动识别元数据与内嵌歌词；TTML / LRC / QRC / KRC / YRC 等格式可转 TTML |
| **预览** | Apple Music 风歌词板：逐字点亮、当前行清晰、上下行模糊淡出、背景到点展开 |
| **简繁** | 歌词简↔繁一键互转（只转中文）；界面可切繁體 |
| **导出** | 下载 TTML，或直嵌 MP3 / FLAC；覆盖可撤销，失败行可单独重试 |

<p align="center"><img alt="工作流程" src="assets/workflow-v3.svg" width="760"></p>

1. **载入**歌曲或歌词文件，内嵌 TTML 自动识别
2. **处理**：覆盖注音、覆盖翻译，边听边对轴
3. **预览**：歌词板看效果，逐行可改
4. **导出**：下载 TTML / 直嵌歌曲 / 一键贡献

## // 注音与翻译

- **44 种注音语言**：中国方言（粤语、闽南语、客家话、吴语、四川话、湘语、赣语、晋语、东北话、苗语、普通话）+ 日、韩、俄、泰、越南语等外语，自动识别与手动选择严格绑定，标签统一 `xx-Latn`
- 日语只出日语罗马音、绝不拿拼音凑；粤语出粤拼、默认不带声调数字；英语等拉丁词混排不注音
- 歌名、艺人、作词作曲等开头信息不注音；中文署名不翻译，外语署名可译、人名保留
- 翻译默认免费；也可填大模型 Key（21 家 + 自定义接口），Key 加密存本机、刷新自动恢复、导出不带 Key

## // 歌词仓库

登录 GitHub 后点「一键贡献」，歌词存进[歌词仓库](https://github.com/zjbenjamin/ttml-lyrics)：文件名统一「歌名 - 歌手.ttml」，自动查重、自动生成发行版注明来源；其他人自动 fork 提 PR。**搜索歌词不用登录**，在工具里搜歌名 / 歌手即可下载、预览。

> 隐私：歌词和歌曲只在本机浏览器处理、不上传；填大模型 Key 时歌词会发到你选的服务商，一键贡献会把歌词公开到歌词仓库。

## // 联系

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="assets/buttons/email-v3.svg" width="66" height="28"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="assets/buttons/weibo-v3.svg" width="66" height="28"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云" src="assets/buttons/netease-v3.svg" width="76" height="28"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="assets/buttons/douyin-v3.svg" width="66" height="28"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="assets/buttons/x-v3.svg" width="53" height="28"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram-v3.svg" width="94" height="28"></a>
</p>

<p align="center"><sub>运营者 Rock · 有问题或想法，Telegram 找我最快。</sub></p>
