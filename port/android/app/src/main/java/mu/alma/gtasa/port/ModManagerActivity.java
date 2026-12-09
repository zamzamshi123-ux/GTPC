package mu.alma.gtasa.port;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ClipData;
import android.content.Intent;
import android.content.SharedPreferences;
import android.database.Cursor;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.os.Bundle;
import android.provider.OpenableColumns;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.Switch;
import android.widget.TextView;
import android.widget.Toast;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

/**
 * Separate Android Mod Manager (outside GTA San Andreas's original menus).
 *
 * Allows users to:
 *  - Import .cs, .csa, .csi, .fxt, ARM64 .so plugins, or .zip archives via SAF
 *  - Validate supported mod types & flag x86-only incompatibilities
 *  - Enable or disable individual mods (persisted in <game_dir>/cleo/mods.conf)
 *  - Launch GTA San Andreas directly with the selected mods
 */
public class ModManagerActivity extends Activity {

    private static final int REQUEST_IMPORT_MODS = 101;
    static final String EXTRA_GAME_DIR = "game_dir";

    private static final class ModEntry {
        final File file;
        final String name;
        final String category; // "CLEO", "FXT", "PLUGIN"
        final CleoScriptValidator.Result validation;
        boolean enabled;

        ModEntry(File file, String category, CleoScriptValidator.Result validation, boolean enabled) {
            this.file = file;
            this.name = file.getName();
            this.category = category;
            this.validation = validation;
            this.enabled = enabled;
        }
    }

    private File gameDir;
    private File cleoDir;
    private File fxtDir;
    private File pluginDir;
    private File modsConfFile;

    private final Map<String, Boolean> enabledMap = new LinkedHashMap<String, Boolean>();
    private final List<ModEntry> mods = new ArrayList<ModEntry>();

    private LinearLayout listContainer;
    private TextView summaryView;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);

        SharedPreferences prefs = getSharedPreferences(LauncherSettings.PREFS, MODE_PRIVATE);
        String dirPath = getIntent().getStringExtra(EXTRA_GAME_DIR);
        if (dirPath == null || dirPath.trim().isEmpty())
            dirPath = prefs.getString(LauncherSettings.KEY_DIR, LauncherSettings.DEFAULT_DIR);

        gameDir = new File(dirPath);
        cleoDir = new File(gameDir, "cleo");
        fxtDir = new File(cleoDir, "cleo_text");
        pluginDir = new File(cleoDir, "plugins");
        modsConfFile = new File(cleoDir, "mods.conf");

        setContentView(buildUi());
        refreshMods();
    }

    private View buildUi() {
        ScrollView scroll = new ScrollView(this);
        GradientDrawable bg = new GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                new int[]{0xFF07090A, 0xFF101716, 0xFF07090A});
        scroll.setBackground(bg);
        scroll.setFillViewport(true);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(24), dp(20), dp(24), dp(28));
        scroll.addView(root, new ScrollView.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        TextView eyebrow = label("CLEO  \u00b7  ARM64 RUNTIME", 12, 0xFFF0C15A, true);
        eyebrow.setLetterSpacing(0.28f);
        root.addView(eyebrow);

        TextView title = label("MOD MANAGER", 28, 0xFFF7F8F8, true);
        title.setLetterSpacing(0.05f);
        root.addView(title);

        summaryView = label("", 12, 0xFFA7B0B4, false);
        summaryView.setPadding(0, dp(4), 0, dp(14));
        root.addView(summaryView);

        // Action row: Import Mods (SAF) + Refresh
        LinearLayout actions = new LinearLayout(this);
        actions.setOrientation(LinearLayout.HORIZONTAL);
        Button importBtn = new Button(this);
        importBtn.setText("Import Mods (SAF)");
        importBtn.setTextColor(0xFF0B0D0E);
        GradientDrawable importBg = new GradientDrawable(
                GradientDrawable.Orientation.LEFT_RIGHT,
                new int[]{0xFFF7D887, 0xFFE0A93C});
        importBg.setCornerRadius(dp(6));
        importBtn.setBackground(importBg);
        importBtn.setTypeface(Typeface.DEFAULT_BOLD);
        importBtn.setOnClickListener(v -> openFilePicker());

        Button refreshBtn = new Button(this);
        refreshBtn.setText("Rescan");
        refreshBtn.setOnClickListener(v -> refreshMods());

        LinearLayout.LayoutParams p1 = new LinearLayout.LayoutParams(0, dp(48), 1.4f);
        p1.rightMargin = dp(8);
        actions.addView(importBtn, p1);
        actions.addView(refreshBtn, new LinearLayout.LayoutParams(0, dp(48), 0.7f));
        root.addView(actions);

        TextView supportedNote = label(
                "Supported: .cs (PC CLEO), .csa (Android auto), .csi (Menu-invoked), "
                        + ".fxt (Text), .so (ARM64 plugins), .zip (Archives). "
                        + "x86 DLL/memory mods are flagged and safely blocked.",
                11, 0xFF7D878D, false);
        supportedNote.setPadding(0, dp(8), 0, dp(12));
        root.addView(supportedNote);

        listContainer = new LinearLayout(this);
        listContainer.setOrientation(LinearLayout.VERTICAL);
        root.addView(listContainer, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        // Bottom buttons: Launch Game + Back to Launcher
        LinearLayout bottomRow = new LinearLayout(this);
        bottomRow.setOrientation(LinearLayout.HORIZONTAL);
        LinearLayout.LayoutParams bottomParams = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        bottomParams.topMargin = dp(20);

        Button backBtn = new Button(this);
        backBtn.setText("Launcher");
        backBtn.setOnClickListener(v -> finish());

        Button launchBtn = new Button(this);
        launchBtn.setText("LAUNCH GTA SA");
        launchBtn.setTextColor(0xFF0B0D0E);
        launchBtn.setTypeface(Typeface.DEFAULT_BOLD);
        GradientDrawable playBg = new GradientDrawable(
                GradientDrawable.Orientation.LEFT_RIGHT,
                new int[]{0xFFF7D887, 0xFFE0A93C});
        playBg.setCornerRadius(dp(6));
        launchBtn.setBackground(playBg);
        launchBtn.setOnClickListener(v -> launchGame());

        LinearLayout.LayoutParams bp1 = new LinearLayout.LayoutParams(0, dp(54), 0.7f);
        bp1.rightMargin = dp(8);
        bottomRow.addView(backBtn, bp1);
        bottomRow.addView(launchBtn, new LinearLayout.LayoutParams(0, dp(54), 1.5f));
        root.addView(bottomRow, bottomParams);

        return scroll;
    }

    private void openFilePicker() {
        Intent intent = new Intent(Intent.ACTION_OPEN_DOCUMENT);
        intent.addCategory(Intent.CATEGORY_OPENABLE);
        intent.setType("*/*");
        intent.putExtra(Intent.EXTRA_ALLOW_MULTIPLE, true);
        try {
            startActivityForResult(intent, REQUEST_IMPORT_MODS);
        } catch (Exception e) {
            Toast.makeText(this, "Could not open file picker: " + e.getMessage(),
                    Toast.LENGTH_LONG).show();
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode != REQUEST_IMPORT_MODS || resultCode != RESULT_OK || data == null)
            return;

        ensureDirs();
        List<Uri> uris = new ArrayList<Uri>();
        ClipData clip = data.getClipData();
        if (clip != null) {
            for (int i = 0; i < clip.getItemCount(); i++)
                uris.add(clip.getItemAt(i).getUri());
        } else if (data.getData() != null) {
            uris.add(data.getData());
        }

        int imported = 0;
        int skipped = 0;
        for (Uri uri : uris) {
            String name = queryDisplayName(uri);
            if (name == null)
                continue;
            String lower = name.toLowerCase();
            if (lower.endsWith(".zip")) {
                int[] counts = importZip(uri);
                imported += counts[0];
                skipped += counts[1];
            } else if (isSupportedModFile(lower)) {
                if (importSingleUri(uri, name))
                    imported++;
                else
                    skipped++;
            } else {
                skipped++;
            }
        }

        Toast.makeText(this,
                "Imported " + imported + " mod file(s)" + (skipped > 0 ? (", skipped " + skipped) : ""),
                Toast.LENGTH_LONG).show();
        refreshMods();
    }

    private boolean isSupportedModFile(String lower) {
        return lower.endsWith(".cs") || lower.endsWith(".csa") || lower.endsWith(".csi")
                || lower.endsWith(".fxt") || lower.endsWith(".so");
    }

    private File targetDirForFile(String lowerName) {
        if (lowerName.endsWith(".fxt"))
            return fxtDir;
        if (lowerName.endsWith(".so"))
            return pluginDir;
        return cleoDir;
    }

    private boolean importSingleUri(Uri uri, String rawName) {
        String safeName = new File(rawName).getName();
        File dest = new File(targetDirForFile(safeName.toLowerCase()), safeName);
        try (InputStream in = getContentResolver().openInputStream(uri);
             FileOutputStream out = new FileOutputStream(dest)) {
            if (in == null)
                return false;
            byte[] buf = new byte[16384];
            int n;
            while ((n = in.read(buf)) > 0)
                out.write(buf, 0, n);
            enabledMap.put(safeName, true);
            saveModsConf();
            return true;
        } catch (IOException e) {
            return false;
        }
    }

    private int[] importZip(Uri uri) {
        int imported = 0;
        int skipped = 0;
        try (InputStream in = getContentResolver().openInputStream(uri);
             ZipInputStream zis = new ZipInputStream(in)) {
            ZipEntry entry;
            byte[] buf = new byte[16384];
            while ((entry = zis.getNextEntry()) != null) {
                if (entry.isDirectory())
                    continue;
                String baseName = new File(entry.getName()).getName();
                if (baseName.isEmpty() || baseName.contains(".."))
                    continue;
                String lower = baseName.toLowerCase();
                if (!isSupportedModFile(lower)) {
                    skipped++;
                    continue;
                }
                File dest = new File(targetDirForFile(lower), baseName);
                try (FileOutputStream out = new FileOutputStream(dest)) {
                    int n;
                    while ((n = zis.read(buf)) > 0)
                        out.write(buf, 0, n);
                    enabledMap.put(baseName, true);
                    imported++;
                }
            }
            saveModsConf();
        } catch (IOException e) {
            skipped++;
        }
        return new int[]{imported, skipped};
    }

    private String queryDisplayName(Uri uri) {
        Cursor cursor = getContentResolver().query(uri, null, null, null, null);
        if (cursor != null) {
            try {
                if (cursor.moveToFirst()) {
                    int idx = cursor.getColumnIndex(OpenableColumns.DISPLAY_NAME);
                    if (idx >= 0)
                        return cursor.getString(idx);
                }
            } finally {
                cursor.close();
            }
        }
        String path = uri.getPath();
        return path == null ? null : new File(path).getName();
    }

    private void ensureDirs() {
        if (!cleoDir.exists())
            cleoDir.mkdirs();
        if (!fxtDir.exists())
            fxtDir.mkdirs();
        if (!pluginDir.exists())
            pluginDir.mkdirs();
    }

    private void loadModsConf() {
        enabledMap.clear();
        if (!modsConfFile.isFile())
            return;
        try (BufferedReader br = new BufferedReader(new FileReader(modsConfFile))) {
            String line;
            while ((line = br.readLine()) != null) {
                String t = line.trim();
                if (t.isEmpty() || t.startsWith("#") || t.startsWith(";"))
                    continue;
                int eq = t.indexOf('=');
                if (eq <= 0)
                    continue;
                String k = t.substring(0, eq).trim();
                String v = t.substring(eq + 1).trim();
                enabledMap.put(k, !"0".equals(v) && !"false".equalsIgnoreCase(v));
            }
        } catch (IOException ignored) {
        }
    }

    private void saveModsConf() {
        ensureDirs();
        try (FileWriter fw = new FileWriter(modsConfFile)) {
            fw.write("# Managed by GTA SA Port Mod Manager\n");
            for (Map.Entry<String, Boolean> e : enabledMap.entrySet()) {
                fw.write(e.getKey() + "=" + (e.getValue() ? "1" : "0") + "\n");
            }
        } catch (IOException e) {
            Toast.makeText(this, "Could not save mods.conf: " + e.getMessage(), Toast.LENGTH_SHORT).show();
        }
    }

    private void refreshMods() {
        ensureDirs();
        loadModsConf();
        mods.clear();

        scanDir(cleoDir, "CLEO");
        scanDir(fxtDir, "FXT");
        scanDir(pluginDir, "PLUGIN");

        Collections.sort(mods, new Comparator<ModEntry>() {
            @Override
            public int compare(ModEntry a, ModEntry b) {
                return a.name.compareToIgnoreCase(b.name);
            }
        });

        renderModList();
    }

    private void scanDir(File dir, String category) {
        File[] files = dir.listFiles();
        if (files == null)
            return;
        Arrays.sort(files);
        for (File f : files) {
            if (!f.isFile())
                continue;
            String lower = f.getName().toLowerCase();
            if (!isSupportedModFile(lower))
                continue;
            boolean en = enabledMap.containsKey(f.getName()) ? enabledMap.get(f.getName()) : true;
            CleoScriptValidator.Result res = CleoScriptValidator.validateFile(f);
            mods.add(new ModEntry(f, category, res, en));
        }
    }

    private void renderModList() {
        listContainer.removeAllViews();
        int enabledCount = 0;
        for (ModEntry m : mods) {
            if (m.enabled)
                enabledCount++;
        }
        summaryView.setText("Directory: " + cleoDir.getAbsolutePath()
                + "\nInstalled: " + mods.size() + " mod(s)  \u00b7  Enabled: " + enabledCount);

        if (mods.isEmpty()) {
            TextView empty = label(
                    "No CLEO mods installed yet.\nTap \"Import Mods (SAF)\" to import .cs, .csa, .csi, .fxt, .so, or .zip files.",
                    13, 0xFF8B969B, false);
            empty.setPadding(dp(12), dp(18), dp(12), dp(18));
            listContainer.addView(empty);
            return;
        }

        for (final ModEntry entry : mods) {
            LinearLayout card = new LinearLayout(this);
            card.setOrientation(LinearLayout.VERTICAL);
            card.setPadding(dp(14), dp(12), dp(14), dp(12));
            GradientDrawable cardBg = new GradientDrawable();
            cardBg.setColor(0xFF131A1B);
            cardBg.setCornerRadius(dp(8));
            cardBg.setStroke(dp(1), 0x33F0C15A);
            card.setBackground(cardBg);

            LinearLayout.LayoutParams cardParams = new LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
            cardParams.bottomMargin = dp(10);

            LinearLayout topRow = new LinearLayout(this);
            topRow.setOrientation(LinearLayout.HORIZONTAL);
            topRow.setGravity(Gravity.CENTER_VERTICAL);

            TextView nameView = label(entry.name, 15, 0xFFF3F5F6, true);
            LinearLayout.LayoutParams np = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
            topRow.addView(nameView, np);

            Switch toggle = new Switch(this);
            toggle.setChecked(entry.enabled);
            toggle.setOnCheckedChangeListener((buttonView, isChecked) -> {
                entry.enabled = isChecked;
                enabledMap.put(entry.name, isChecked);
                saveModsConf();
                renderSummaryOnly();
            });
            topRow.addView(toggle);
            card.addView(topRow);

            int badgeColor = 0xFF9BE59B;
            if (entry.validation.status == CleoScriptValidator.Status.PARTIAL)
                badgeColor = 0xFFFFC777;
            else if (entry.validation.status == CleoScriptValidator.Status.INCOMPATIBLE_X86
                    || entry.validation.status == CleoScriptValidator.Status.INVALID)
                badgeColor = 0xFFFF7A7A;

            TextView meta = label(
                    entry.category + "  \u00b7  " + (entry.file.length() / 1024 + 1) + " KB  \u00b7  "
                            + entry.validation.summary,
                    11, badgeColor, false);
            meta.setPadding(0, dp(4), 0, dp(6));
            card.addView(meta);

            Button deleteBtn = new Button(this);
            deleteBtn.setText("Remove");
            deleteBtn.setTextSize(11);
            deleteBtn.setOnClickListener(v -> confirmDelete(entry));
            card.addView(deleteBtn, new LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.WRAP_CONTENT, dp(36)));

            listContainer.addView(card, cardParams);
        }
    }

    private void renderSummaryOnly() {
        int enabledCount = 0;
        for (ModEntry m : mods) {
            if (m.enabled)
                enabledCount++;
        }
        summaryView.setText("Directory: " + cleoDir.getAbsolutePath()
                + "\nInstalled: " + mods.size() + " mod(s)  \u00b7  Enabled: " + enabledCount);
    }

    private void confirmDelete(final ModEntry entry) {
        new AlertDialog.Builder(this)
                .setTitle("Remove mod")
                .setMessage("Delete " + entry.name + " from " + entry.file.getParent() + "?")
                .setPositiveButton("Delete", (d, w) -> {
                    entry.file.delete();
                    enabledMap.remove(entry.name);
                    saveModsConf();
                    refreshMods();
                })
                .setNegativeButton("Cancel", null)
                .show();
    }

    private void launchGame() {
        File gta3 = new File(gameDir, "models/gta3.img");
        File gtadat = new File(gameDir, "data/gta.dat");
        if (!gta3.isFile() || !gtadat.isFile()) {
            Toast.makeText(this, "Game files not found in " + gameDir.getAbsolutePath(),
                    Toast.LENGTH_LONG).show();
            return;
        }
        saveModsConf();
        getSharedPreferences(LauncherSettings.PREFS, MODE_PRIVATE)
                .edit()
                .putBoolean(LauncherSettings.KEY_CLEO_ENABLED, true)
                .apply();
        startActivity(new Intent(this, GameActivity.class));
    }

    private TextView label(String text, int sp, int color, boolean bold) {
        TextView tv = new TextView(this);
        tv.setText(text);
        tv.setTextSize(sp);
        tv.setTextColor(color);
        if (bold)
            tv.setTypeface(Typeface.DEFAULT_BOLD);
        return tv;
    }

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }
}
