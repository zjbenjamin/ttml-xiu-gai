<p align="center">
  <img alt="TTML 修改" src="assets/banner.svg" width="860">
</p>

<p align="center">
<a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="当前版本 v2.3.6" src="assets/buttons/version.svg" width="88" height="32"></a>
<a href="https://github.com/zjbenjamin/ttml-xiu-gai/commits/main"><img alt="Last Commit" src="assets/buttons/last-commit.svg" width="111" height="32"></a>
<a href="https://github.com/zjbenjamin/ttml-xiu-gai"><img alt="Repo Size" src="assets/buttons/repo-size.svg" width="100" height="32"></a>
</p>

# TTML 修改

<p align="center">在浏览器中编辑 TTML 歌词：补充逐词注音、翻译歌词、转换简繁体，完成后导出 TTML 或嵌入 MP3 / FLAC。<br>无需安装或注册；文件在本地处理，不上传到服务器，打开即可使用。</p>

<p align="center"><img alt="在线使用" src="assets/heads/online.svg" width="150" height="44"></p>

<p align="center">
  <a href="https://zjbenjamin.github.io/ttml-xiu-gai/"><img alt="TTML 修改" src="assets/buttons/ttml.svg" width="109" height="32"></a>
  <a href="https://developed-fuchsia-a8puvuns.edgeone.dev/"><img alt="EdgeOne 在线使用" src="assets/buttons/edgeone.svg" width="103" height="32"></a>
  <a href="https://github.com/zjbenjamin/ttml-xiu-gai/releases/latest"><img alt="下载最新版" src="assets/buttons/release.svg" width="115" height="32"></a>
</p>

GitHub Pages 提供最新版（当前 v2.3.6）；EdgeOne 当前暂未同步。离线使用请下载 Release 中的单文件版并双击打开。首次使用请先阅读[使用须知](https://zjbenjamin.github.io/ttml-xiu-gai/notice.html)。

<p align="center"><img alt="功能一览" src="assets/heads/features.svg" width="150" height="44"></p>

<p align="center">
  <img alt="注音逐词对齐" src="assets/cards/roman.svg" width="380">
  <img alt="翻译整行理解" src="assets/cards/trans.svg" width="380">
</p>
<p align="center">
  <img alt="歌曲文件置顶" src="assets/cards/load.svg" width="380">
  <img alt="歌词板预览" src="assets/cards/board.svg" width="380">
</p>
<p align="center">
  <img alt="简繁互转" src="assets/cards/s2t.svg" width="380">
  <img alt="导出与直嵌" src="assets/cards/embed.svg" width="380">
</p>

- 注音与翻译分别支持独立处理和进度显示；仅在生成成功后覆盖原内容，可撤销，并可对失败行单独重试
- 自动识别歌名、艺人、作词作曲等元数据，不为元数据注音；中文署名不翻译，外语署名可翻译
- 歌词板支持多行并行预览、逐字高亮，并在导出前展示所有变更
- 一键切换歌词简繁体（仅处理中文），界面同时支持繁体显示

<p align="center"><img alt="怎么用" src="assets/heads/steps.svg" width="130" height="44"></p>

<p align="center">
  <img alt="工作流程" src="assets/workflow.svg" width="760">
</p>

1. **载入**：添加歌曲文件以识别内嵌 TTML，或拖入、粘贴 TTML / LRC 歌词
2. **处理**：生成注音或翻译，并在播放时对齐歌词时间轴
3. **预览**：使用歌词板逐行检查效果，必要时进行修改、重译或重新注音
4. **导出**：下载 TTML、嵌入 MP3 / FLAC，或一键贡献到歌词仓库

<p align="center"><img alt="注音语言" src="assets/heads/langs.svg" width="150" height="44"></p>

注音语言严格匹配：识别到哪种语言就使用对应的注音体系，不混用读音规则。例如日语使用日语罗马音，粤语默认使用不带声调数字的粤拼。注音按词拆分，与原文时间分段逐一对齐，播放器会在每个词上方显示注音。

- **中国方言**：粤语、闽南语 / 台语、客家话、吴语、四川话、湘语、赣语、晋语、东北话、苗语、普通话
- **其他语言**：日语、韩语、俄语、乌克兰语、希腊语、阿拉伯语、希伯来语、泰语、印地语等

<p align="center"><img alt="翻译和大模型" src="assets/heads/llm.svg" width="190" height="44"></p>

翻译以完整歌词行为单位，理解语境后再输出，不拼接逐词释义；支持还原拉长唱法（如 `Trou a a a ble` → `Trouble`）并翻译背景歌词。默认提供免费翻译；也可填写大模型 Key，支持 21 家服务商及自定义 OpenAI 兼容接口。Key 在本机浏览器中加密保存并随刷新恢复，不会写入导出的歌词文件。

## 一键贡献

登录 GitHub 后，点击「一键贡献」，即可将歌词提交到[歌词仓库](https://github.com/zjbenjamin/ttml-lyrics)。仓库以「歌名 - 歌手.ttml」统一文件名，并在提交前自动查重。仓库维护者可直接入库并生成发行版；其他贡献者会通过 fork 自动发起 PR，审核合并后同样自动生成发行版并标注来源。仓库内歌词可直接下载，也可通过「预览歌词」打开歌词板。Fork 本工具后，站点会自动绑定 Fork 者的歌词仓库。

<p align="center"><img alt="隐私" src="assets/heads/privacy.svg" width="110" height="44"></p>

歌词和歌曲文件默认只在本机浏览器中处理，不会上传。使用大模型 Key 时，所选服务商会接收待翻译的歌词；使用「一键贡献」时，歌词会公开到歌词仓库。完整说明请阅读[使用须知](https://zjbenjamin.github.io/ttml-xiu-gai/notice.html)。

格式：歌词 TTML（Apple Music 格式）；歌曲 MP3、FLAC、M4A、OGG、WAV（直嵌只支持 MP3 / FLAC）。

<p align="center"><img alt="联系" src="assets/heads/contact.svg" width="110" height="44"></p>

<p align="center">
  <a href="mailto:rockdev2003@gmail.com"><img alt="邮箱" src="assets/buttons/email.svg" width="76" height="32"></a>
  <a href="https://weibo.com/u/3649199135"><img alt="微博" src="assets/buttons/weibo.svg" width="76" height="32"></a>
  <a href="https://163cn.tv/bmP5ABNm"><img alt="网易云" src="assets/buttons/netease.svg" width="87" height="32"></a>
  <a href="https://v.douyin.com/sky3pD3m8B4/"><img alt="抖音" src="assets/buttons/douyin.svg" width="76" height="32"></a>
  <a href="https://x.com/TheRock_Dev"><img alt="X" src="assets/buttons/x.svg" width="61" height="32"></a>
  <a href="https://t.me/ttmlxiugai"><img alt="Telegram" src="assets/buttons/telegram.svg" width="108" height="32"></a>
</p>

<p align="center">运营者 Rock · 用出问题或有想法，Telegram 找我最快。</p>
