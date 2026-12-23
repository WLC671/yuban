package com.yuban.lingopal;

import android.os.Bundle;
import android.webkit.WebSettings;

import com.getcapacitor.Bridge;
import com.getcapacitor.BridgeActivity;

/**
 * 语伴 / LingoPal
 *
 * Android WebView 默认 mediaPlaybackRequiresUserGesture=true，会让学习卡片里的
 * 自动朗读被静默拦截（点了没声音）。这里关掉该限制，让内嵌 mp3 能自动播放；
 * 若用户在设置里选"手动"，页面端自己控制不播放。
 * TextZoom 固定 100，避免系统字体放大把移动端布局撑破（应用内已有字号档位）。
 *
 * 3.1 修订：注入 YubanIcon 原生桥，让设置里的「图标文字 / 主题色」真正切换
 * 桌面启动器图标（activity-alias 方案，见 YubanIconBridge）。
 */
public class MainActivity extends BridgeActivity {

    private boolean iconBridgeAdded = false;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        applyWebSettings();
        installIconBridge();
    }

    @Override
    public void onStart() {
        super.onStart();
        applyWebSettings();
        installIconBridge();
    }

    private void applyWebSettings() {
        Bridge bridge = getBridge();
        if (bridge == null || bridge.getWebView() == null) {
            return;
        }
        WebSettings settings = bridge.getWebView().getSettings();
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setDomStorageEnabled(true);
        settings.setDatabaseEnabled(true);
        settings.setJavaScriptEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setTextZoom(100);
    }

    private void installIconBridge() {
        if (iconBridgeAdded) return;
        Bridge bridge = getBridge();
        if (bridge == null || bridge.getWebView() == null) {
            return;
        }
        try {
            bridge.getWebView().addJavascriptInterface(new YubanIconBridge(this), "YubanIcon");
            iconBridgeAdded = true;
        } catch (Throwable ignored) {
        }
    }
}
