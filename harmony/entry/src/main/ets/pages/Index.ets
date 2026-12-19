import { webview } from '@kit.ArkWeb';

/**
 * 语伴主界面：一个全屏 Web 组件，加载本地 rawfile 里的 index.html。
 * - domStorageAccess(true)：localStorage 持久化学习进度（覆盖升级不丢数据）
 * - javaScriptAccess(true)：允许页面脚本
 * - onlineImageAccess(false)：纯离线，不请求网络图片
 */
@Entry
@Component
struct Index {
  controller: webview.WebviewController = new webview.WebviewController();

  build() {
    Column() {
      Web({ src: $rawfile('index.html'), controller: this.controller })
        .width('100%')
        .height('100%')
        .javaScriptAccess(true)
        .domStorageAccess(true)
        .fileAccess(true)
        .onlineImageAccess(false)
        .backgroundColor(Color.White)
    }
    .width('100%')
    .height('100%')
  }
}
