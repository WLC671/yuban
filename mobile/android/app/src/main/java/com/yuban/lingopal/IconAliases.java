package com.yuban.lingopal;

/**
 * 3.1 修订：图标组合 → 启动器 activity-alias 映射。
 * 由 tools/gen_android_icons.js 自动生成，请勿手改。
 */
final class IconAliases {

    private IconAliases() {}

    static final String PKG = "com.yuban.lingopal.";
    static final String DEFAULT_ALIAS = PKG + "IconDefault";

    /** 图标文字代码（与页面 ICON_TEXTS 一致，下标即 t 编号） */
    private static final String[] TEXT_CODES = {"", "en", "ja", "ko", "ru", "ar", "th", "ta", "bn", "bo", "am"};

    /** 语言主题色代码（ICON_COLORS 的全部键）以及对应的渐变编号（-1 = 默认紫） */
    private static final String[] COLOR_CODES = {"zh", "en", "ja", "ko", "es", "de", "yue", "fr", "ru", "th", "eo", "ain", "bo", "mn", "ug", "za", "ii", "khb", "hea", "kmc", "tji", "haw", "ta", "bn", "gu", "mr", "ur", "vi", "ar", "fa", "ha", "ckb", "ps", "sw", "yo", "ig", "am", "gn", "qu", "id", "fil", "jv", "sh", "sc", "nan", "hak", "teo", "wz", "nt", "brl", "is", "fo", "cy", "ga", "gd", "eu", "ca", "gl", "sl", "lt", "lv", "et", "fi", "hu", "mt", "kk", "ky", "tg", "lo", "km", "my", "si", "ne", "dz", "so", "zu", "xh", "nv", "ay", "mi", "math"};
    private static final int[] COLOR_INDEX = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 9, 18, 19, 38, 20, 21, 22, 23, 24, 25, 26, 27, 28, 25, 29, 30, 31, 32, 33, 34, 35, 8, 36, 37, 39, 40, 41, 42, 43, 44, 45, 46, 5, 43, 20, 41, 38, 22, 4, 7, 13, 15, 44, 30, 3, 33, 8, 27, 16, 17, 40, 14, 23, 0, 21, 12, 28, 31, 32, 37, 35, 11, -1};

    static String aliasFor(String lang, String color) {
        int ti = 0;
        if (lang != null && !lang.isEmpty()) {
            for (int i = 0; i < TEXT_CODES.length; i++) {
                if (TEXT_CODES[i].equals(lang)) { ti = i; break; }
            }
        }
        int ci = -1;
        if (color != null && !color.isEmpty()) {
            for (int i = 0; i < COLOR_CODES.length; i++) {
                if (COLOR_CODES[i].equals(color)) { ci = COLOR_INDEX[i]; break; }
            }
        }
        if (ti == 0 && ci < 0) return DEFAULT_ALIAS;
        return PKG + "Icon_t" + ti + (ci < 0 ? "_d" : "_c" + ci);
    }
}
