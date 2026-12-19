import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';

export default class EntryAbility extends UIAbility {
  onCreate(_want: Want, _launchParam: AbilityConstant.LaunchParam): void {
  }

  onWindowStageCreate(windowStage: window.WindowStage): void {
    // 加载 Web 组件壳：本地 HTML + 内嵌字体/音频，纯离线运行
    windowStage.loadContent('pages/Index');
  }

  onForeground(): void {
  }

  onBackground(): void {
  }

  onWindowStageDestroy(): void {
  }

  onDestroy(): void {
  }
}
