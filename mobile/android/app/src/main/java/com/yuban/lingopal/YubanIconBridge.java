package com.yuban.lingopal;

import android.content.Context;
import android.content.SharedPreferences;
import android.webkit.JavascriptInterface;

/**
 * 3.1 修订：桌面启动器图标切换桥。
 *
 * 页面里的 applyAppIcon() 会调用 window.YubanIcon.setIcon(iconLang, iconColor)：
 *   iconLang  —— 图标文字代码（'' = 语伴，其余如 en/ja/ko/ru/ar/th/ta/bn/bo/am）
 *   iconColor —— 主题色来源语言代码（'' = 默认品牌紫，其余见 ICON_COLORS）
 * 这里把它换算成一个 activity-alias（见 IconAliases 与 AndroidManifest 里的
 * ICON_ALIASES 区块），用 PackageManager 只启用目标别名、禁用旧别名，
 * 于是桌面/任务栏上显示的图标会立即跟着设置变化。选择结果写进
 * SharedPreferences，下次启动时页面若还没调用也不会丢。
 */
public class YubanIconBridge {

    private static final String PREF = "yuban_icon";
    private static final String KEY = "alias";

    private final Context ctx;

    public YubanIconBridge(Context c) {
        this.ctx = c.getApplicationContext();
    }

    @JavascriptInterface
    public void setIcon(String lang, String color) {
        String target;
        try {
            target = IconAliases.aliasFor(lang, color);
        } catch (Throwable t) {
            return;
        }
        if (target == null || target.isEmpty()) return;

        SharedPreferences sp = ctx.getSharedPreferences(PREF, Context.MODE_PRIVATE);
        String cur = sp.getString(KEY, IconAliases.DEFAULT_ALIAS);
        if (target.equals(cur)) return;

        try {
            android.content.pm.PackageManager pm = ctx.getPackageManager();
            // 先启用新别名，再禁用旧别名，避免中间状态被桌面识别成「应用被卸载」
            pm.setComponentEnabledSetting(
                    new android.content.ComponentName(ctx, target),
                    android.content.pm.PackageManager.COMPONENT_ENABLED_STATE_ENABLED,
                    android.content.pm.PackageManager.DONT_KILL_APP);
            if (cur != null && !cur.equals(target)) {
                pm.setComponentEnabledSetting(
                        new android.content.ComponentName(ctx, cur),
                        android.content.pm.PackageManager.COMPONENT_ENABLED_STATE_DISABLED,
                        android.content.pm.PackageManager.DONT_KILL_APP);
            }
            sp.edit().putString(KEY, target).apply();
        } catch (Throwable ignored) {
        }
    }

    @JavascriptInterface
    public String getIcon() {
        try {
            return ctx.getSharedPreferences(PREF, Context.MODE_PRIVATE)
                    .getString(KEY, IconAliases.DEFAULT_ALIAS);
        } catch (Throwable t) {
            return IconAliases.DEFAULT_ALIAS;
        }
    }
}
