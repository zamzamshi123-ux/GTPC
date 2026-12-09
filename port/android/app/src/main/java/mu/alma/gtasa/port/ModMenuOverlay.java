package mu.alma.gtasa.port;

import android.content.Context;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

import java.util.ArrayList;
import java.util.List;

/**
 * Custom In-Game Mod Menu & Trainer Overlay (separate from GTA SA's original UI).
 *
 * Supports both touch interaction and physical gamepad navigation:
 *   - Toggle menu: Tap "MOD" pill button OR press L1 + R1 + D-Pad Down
 *   - Navigate:    D-Pad Up / Down
 *   - Activate:    Cross / A / Enter
 *   - Switch Tab:  L1 / R1
 *   - Close:       Circle / B / Back
 */
public class ModMenuOverlay extends LinearLayout {

    // Must match CleoTrainerAction in port/android/cleo/cleo_runtime.h
    private static final int TRAINER_HEALTH_ARMOR_MONEY = 1;
    private static final int TRAINER_TOGGLE_GOD_MODE = 2;
    private static final int TRAINER_TOGGLE_INF_SPRINT = 3;
    private static final int TRAINER_TOGGLE_NEVER_WANTED = 4;
    private static final int TRAINER_CLEAR_WANTED = 5;
    private static final int TRAINER_WEAPONS_SET_1 = 6;
    private static final int TRAINER_WEAPONS_SET_2 = 7;
    private static final int TRAINER_WEAPONS_SET_3 = 8;
    private static final int TRAINER_TOGGLE_INF_AMMO = 9;
    private static final int TRAINER_REPAIR_FLIP_CAR = 10;
    private static final int TRAINER_TOGGLE_CAR_GOD = 11;
    private static final int TRAINER_MAX_STATS = 12;
    private static final int TRAINER_GIVE_JETPACK = 13;
    private static final int TRAINER_GIVE_PARACHUTE = 14;
    private static final int TRAINER_TIME_MORNING = 15;
    private static final int TRAINER_TIME_NOON = 16;
    private static final int TRAINER_TIME_DUSK = 17;
    private static final int TRAINER_TIME_MIDNIGHT = 18;
    private static final int TRAINER_TOGGLE_LOCK_TIME = 19;
    private static final int TRAINER_WEATHER_SUNNY = 20;
    private static final int TRAINER_WEATHER_STORM = 21;
    private static final int TRAINER_SPAWN_VEHICLE = 22;

    private static final String[] TAB_NAMES = {"TRAINER", "VEHICLES", "CLEO (.csi)", "MODS"};

    private static final class MenuItem {
        final String label;
        final String badge;
        final Runnable action;

        MenuItem(String label, String badge, Runnable action) {
            this.label = label;
            this.badge = badge;
            this.action = action;
        }
    }

    private final List<MenuItem> items = new ArrayList<MenuItem>();
    private final List<TextView> rowViews = new ArrayList<TextView>();
    private final TextView[] tabButtons = new TextView[TAB_NAMES.length];

    private LinearLayout listLayout;
    private ScrollView scrollView;
    private TextView hintView;

    private int activeTab = 0;
    private int selectedIndex = 0;
    private boolean l1Held = false;
    private boolean r1Held = false;

    public ModMenuOverlay(Context context) {
        super(context);
        setOrientation(VERTICAL);
        setVisibility(GONE);
        setClickable(true);
        setFocusable(true);
        setFocusableInTouchMode(true);

        GradientDrawable panelBg = new GradientDrawable();
        panelBg.setColor(0xE60C1113);
        panelBg.setCornerRadius(dp(10));
        panelBg.setStroke(dp(1), 0xAAF0C15A);
        setBackground(panelBg);
        setPadding(dp(14), dp(12), dp(14), dp(12));

        // Header bar
        LinearLayout header = new LinearLayout(context);
        header.setOrientation(HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);

        TextView title = new TextView(context);
        title.setText("CLEO & TRAINER");
        title.setTextColor(0xFFF0C15A);
        title.setTextSize(15);
        title.setTypeface(Typeface.DEFAULT_BOLD);
        title.setLetterSpacing(0.12f);
        header.addView(title, new LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f));

        Button closeBtn = new Button(context);
        closeBtn.setText("X");
        closeBtn.setTextColor(0xFFF3F5F6);
        closeBtn.setTextSize(12);
        closeBtn.setBackgroundColor(0x44FFFFFF);
        closeBtn.setOnClickListener(v -> closeMenu());
        header.addView(closeBtn, new LayoutParams(dp(40), dp(32)));
        addView(header);

        // Tabs
        LinearLayout tabsRow = new LinearLayout(context);
        tabsRow.setOrientation(HORIZONTAL);
        LayoutParams tabsParams = new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        tabsParams.topMargin = dp(8);
        tabsParams.bottomMargin = dp(8);
        for (int i = 0; i < TAB_NAMES.length; i++) {
            final int tabIdx = i;
            TextView tab = new TextView(context);
            tab.setText(TAB_NAMES[i]);
            tab.setGravity(Gravity.CENTER);
            tab.setTextSize(11);
            tab.setTypeface(Typeface.DEFAULT_BOLD);
            tab.setPadding(dp(6), dp(6), dp(6), dp(6));
            tab.setOnClickListener(v -> {
                activeTab = tabIdx;
                selectedIndex = 0;
                rebuildItems();
            });
            LayoutParams tp = new LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f);
            tp.rightMargin = (i + 1 < TAB_NAMES.length) ? dp(4) : 0;
            tabsRow.addView(tab, tp);
            tabButtons[i] = tab;
        }
        addView(tabsRow, tabsParams);

        // Scrollable item list
        scrollView = new ScrollView(context);
        listLayout = new LinearLayout(context);
        listLayout.setOrientation(VERTICAL);
        scrollView.addView(listLayout, new ScrollView.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        addView(scrollView, new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f));

        hintView = new TextView(context);
        hintView.setText("Pad: D-Pad Move \u00b7 A Select \u00b7 L1/R1 Tabs \u00b7 B Close");
        hintView.setTextColor(0xFF8B969B);
        hintView.setTextSize(10);
        hintView.setPadding(0, dp(6), 0, 0);
        addView(hintView);
    }

    public boolean isOpen() {
        return getVisibility() == VISIBLE;
    }

    public void openMenu() {
        setVisibility(VISIBLE);
        selectedIndex = 0;
        rebuildItems();
        requestFocus();
    }

    public void closeMenu() {
        setVisibility(GONE);
    }

    public void toggleMenu() {
        if (isOpen())
            closeMenu();
        else
            openMenu();
    }

    /**
     * Handles physical gamepad buttons both when closed (L1+R1+D-Pad Down combo)
     * and when open (D-Pad, A/Cross, B/Circle, L1/R1).
     */
    public boolean handleKeyEvent(KeyEvent event) {
        int code = event.getKeyCode();
        boolean down = (event.getAction() == KeyEvent.ACTION_DOWN);

        if (code == KeyEvent.KEYCODE_BUTTON_L1)
            l1Held = down;
        else if (code == KeyEvent.KEYCODE_BUTTON_R1)
            r1Held = down;

        if (!isOpen()) {
            if (down && l1Held && r1Held && code == KeyEvent.KEYCODE_DPAD_DOWN) {
                openMenu();
                return true;
            }
            return false;
        }

        if (!down)
            return true;

        switch (code) {
        case KeyEvent.KEYCODE_DPAD_UP:
            if (!items.isEmpty()) {
                selectedIndex = (selectedIndex - 1 + items.size()) % items.size();
                updateSelectionHighlight();
            }
            return true;

        case KeyEvent.KEYCODE_DPAD_DOWN:
            if (!items.isEmpty()) {
                selectedIndex = (selectedIndex + 1) % items.size();
                updateSelectionHighlight();
            }
            return true;

        case KeyEvent.KEYCODE_BUTTON_A:
        case KeyEvent.KEYCODE_DPAD_CENTER:
        case KeyEvent.KEYCODE_ENTER:
            if (selectedIndex >= 0 && selectedIndex < items.size()) {
                items.get(selectedIndex).action.run();
                rebuildItems();
            }
            return true;

        case KeyEvent.KEYCODE_BUTTON_L1:
            activeTab = (activeTab - 1 + TAB_NAMES.length) % TAB_NAMES.length;
            selectedIndex = 0;
            rebuildItems();
            return true;

        case KeyEvent.KEYCODE_BUTTON_R1:
            activeTab = (activeTab + 1) % TAB_NAMES.length;
            selectedIndex = 0;
            rebuildItems();
            return true;

        case KeyEvent.KEYCODE_BUTTON_B:
        case KeyEvent.KEYCODE_BACK:
        case KeyEvent.KEYCODE_ESCAPE:
            closeMenu();
            return true;

        default:
            return true;
        }
    }

    private void rebuildItems() {
        for (int i = 0; i < TAB_NAMES.length; i++) {
            GradientDrawable tb = new GradientDrawable();
            tb.setCornerRadius(dp(4));
            if (i == activeTab) {
                tb.setColor(0xFFF0C15A);
                tabButtons[i].setTextColor(0xFF0B0D0E);
            } else {
                tb.setColor(0xFF1A2326);
                tabButtons[i].setTextColor(0xFFA7B0B4);
            }
            tabButtons[i].setBackground(tb);
        }

        items.clear();
        if (activeTab == 0) {
            addToggleItem("God Mode (Player)", TRAINER_TOGGLE_GOD_MODE);
            addToggleItem("Infinite Sprint", TRAINER_TOGGLE_INF_SPRINT);
            addToggleItem("Never Wanted", TRAINER_TOGGLE_NEVER_WANTED);
            addActionItem("Health + Armor + $250k", "RUN", TRAINER_HEALTH_ARMOR_MONEY, 0);
            addActionItem("Clear Wanted Level", "RUN", TRAINER_CLEAR_WANTED, 0);
            addActionItem("Max Stats (Stamina/Skills/Muscle)", "RUN", TRAINER_MAX_STATS, 0);
            addActionItem("Weapons Set 1 (Thug)", "GIVE", TRAINER_WEAPONS_SET_1, 0);
            addActionItem("Weapons Set 2 (Pro)", "GIVE", TRAINER_WEAPONS_SET_2, 0);
            addActionItem("Weapons Set 3 (Nutter)", "GIVE", TRAINER_WEAPONS_SET_3, 0);
            addToggleItem("Infinite Ammo / Fast Reload", TRAINER_TOGGLE_INF_AMMO);
            addActionItem("Give Jetpack", "SPAWN", TRAINER_GIVE_JETPACK, 0);
            addActionItem("Give Parachute", "GIVE", TRAINER_GIVE_PARACHUTE, 0);
            addActionItem("Set Time: Morning (08:00)", "TIME", TRAINER_TIME_MORNING, 0);
            addActionItem("Set Time: Noon (12:00)", "TIME", TRAINER_TIME_NOON, 0);
            addActionItem("Set Time: Dusk (21:00)", "TIME", TRAINER_TIME_DUSK, 0);
            addActionItem("Set Time: Midnight (00:00)", "TIME", TRAINER_TIME_MIDNIGHT, 0);
            addToggleItem("Lock Game Time", TRAINER_TOGGLE_LOCK_TIME);
            addActionItem("Weather: Sunny", "SET", TRAINER_WEATHER_SUNNY, 0);
            addActionItem("Weather: Storm", "SET", TRAINER_WEATHER_STORM, 0);
        } else if (activeTab == 1) {
            addActionItem("Repair & Flip Current Vehicle", "FIX", TRAINER_REPAIR_FLIP_CAR, 0);
            addToggleItem("Vehicle God Mode", TRAINER_TOGGLE_CAR_GOD);
            addVehicleItem("Infernus (Supercar)", 411);
            addVehicleItem("Sultan (Tuner)", 560);
            addVehicleItem("NRG-500 (Sport Bike)", 522);
            addVehicleItem("BMX (Bicycle)", 481);
            addVehicleItem("Monster Truck", 444);
            addVehicleItem("Maverick (Helicopter)", 487);
            addVehicleItem("Hydra (Fighter Jet)", 520);
            addVehicleItem("Rhino (Tank)", 432);
        } else if (activeTab == 2) {
            int count = GameActivity.nativeCleoGetScriptCount();
            for (int i = 0; i < count; i++) {
                String summary = GameActivity.nativeCleoGetScriptSummary(i);
                String[] parts = summary.split("\\|");
                if (parts.length < 6)
                    continue;
                String name = parts[0];
                int type = parseIntSafe(parts[1]);
                int status = parseIntSafe(parts[2]);
                int enabled = parseIntSafe(parts[3]);
                if (type != 2 || enabled == 0)
                    continue;
                final int idx = i;
                final boolean running = (status == 1);
                items.add(new MenuItem(name, running ? "STOP" : "RUN", () -> {
                    if (running)
                        GameActivity.nativeCleoStopScript(idx);
                    else
                        GameActivity.nativeCleoInvokeScript(idx);
                }));
            }
            if (items.isEmpty()) {
                items.add(new MenuItem("No enabled .csi scripts found", "", () -> {}));
            }
        } else if (activeTab == 3) {
            items.add(new MenuItem("Reload All CLEO Scripts", "RELOAD", GameActivity::nativeCleoReloadAll));
            int count = GameActivity.nativeCleoGetScriptCount();
            for (int i = 0; i < count; i++) {
                String summary = GameActivity.nativeCleoGetScriptSummary(i);
                String[] parts = summary.split("\\|");
                if (parts.length < 6)
                    continue;
                String name = parts[0];
                int status = parseIntSafe(parts[2]);
                int ops = parseIntSafe(parts[4]);
                int errOp = parseIntSafe(parts[5]);
                String badge = statusLabel(status, ops, errOp);
                items.add(new MenuItem(name, badge, () -> {}));
            }
        }

        if (selectedIndex >= items.size())
            selectedIndex = Math.max(0, items.size() - 1);

        listLayout.removeAllViews();
        rowViews.clear();
        for (int i = 0; i < items.size(); i++) {
            final int idx = i;
            final MenuItem item = items.get(i);
            TextView row = new TextView(getContext());
            String text = item.badge.isEmpty() ? item.label : (item.label + "   [" + item.badge + "]");
            row.setText(text);
            row.setTextSize(13);
            row.setPadding(dp(10), dp(8), dp(10), dp(8));
            row.setOnClickListener(v -> {
                selectedIndex = idx;
                item.action.run();
                rebuildItems();
            });
            LayoutParams rp = new LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
            rp.bottomMargin = dp(4);
            listLayout.addView(row, rp);
            rowViews.add(row);
        }
        updateSelectionHighlight();
    }

    private void updateSelectionHighlight() {
        for (int i = 0; i < rowViews.size(); i++) {
            TextView row = rowViews.get(i);
            GradientDrawable bg = new GradientDrawable();
            bg.setCornerRadius(dp(5));
            if (i == selectedIndex) {
                bg.setColor(0x44F0C15A);
                bg.setStroke(dp(1), 0xFFF0C15A);
                row.setTextColor(0xFFF7F8F8);
                row.setTypeface(Typeface.DEFAULT_BOLD);
                scrollView.smoothScrollTo(0, Math.max(0, row.getTop() - dp(40)));
            } else {
                bg.setColor(0xFF141C1E);
                row.setTextColor(0xFFD0D7DA);
                row.setTypeface(Typeface.DEFAULT);
            }
            row.setBackground(bg);
        }
    }

    private void addToggleItem(String label, final int toggleAction) {
        boolean on = GameActivity.nativeCleoTrainerToggleState(toggleAction) != 0;
        items.add(new MenuItem(label, on ? "ON" : "OFF",
                () -> GameActivity.nativeCleoTrainerAction(toggleAction, 0)));
    }

    private void addActionItem(String label, String badge, final int action, final int arg) {
        items.add(new MenuItem(label, badge,
                () -> GameActivity.nativeCleoTrainerAction(action, arg)));
    }

    private void addVehicleItem(String label, int modelId) {
        addActionItem("Spawn " + label, "CAR", TRAINER_SPAWN_VEHICLE, modelId);
    }

    private static String statusLabel(int status, int ops, int errOp) {
        switch (status) {
        case 1:  return "RUN (" + ops + " ops)";
        case 2:  return "DONE";
        case 3:  return "DISABLED";
        case 4:  return errOp > 0 ? String.format("ERR 0x%04X", errOp) : "ERROR";
        default: return "READY";
        }
    }

    private static int parseIntSafe(String s) {
        try {
            return Integer.parseInt(s);
        } catch (Exception e) {
            return 0;
        }
    }

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }
}
