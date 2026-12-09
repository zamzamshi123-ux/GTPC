/*
 * Native In-Game Trainer Backend for GTA SA Android PC Port
 *
 * UI actions from ModMenuOverlay (Android UI thread) are queued here and
 * executed safely on the main game thread inside PortCleoTick(), using only
 * the decompiled engine's real C++ APIs (no hardcoded x86 addresses).
 */
#include "cleo_runtime.h"

#include "Control/cheat.h"
#include "Core/Clock.h"
#include "Core/Pad.h"
#include "Core/Pools.h"
#include "Core/Stats.h"
#include "Core/Timer.h"
#include "Core/World.h"
#include "Core/player.h"
#include "Peds/Ped.h"
#include "Peds/PlayerPed.h"
#include "Renderer/weather.h"
#include "Vehicles/Vehicle.h"

#include <pthread.h>
#include <string.h>
#include <vector>

namespace
{

struct TrainerRequest
{
    int action;
    int arg;
};

pthread_mutex_t g_trainerMutex = PTHREAD_MUTEX_INITIALIZER;
std::vector<TrainerRequest> g_queue;

bool g_godMode = false;
bool g_infSprint = false;
bool g_neverWanted = false;
bool g_infAmmo = false;
bool g_carGodMode = false;
bool g_lockTime = false;
uint8 g_lockedHour = 12;
uint8 g_lockedMinute = 0;

void ApplyPlayerProofs(CPlayerPed *ped, bool invincible)
{
    if (!ped)
        return;
    ped->m_nPhysicalFlags.bNotDamagedByBullets = invincible ? 1 : 0;
    ped->m_nPhysicalFlags.bNotDamagedByFlames = invincible ? 1 : 0;
    ped->m_nPhysicalFlags.bNotDamagedByCollisions = invincible ? 1 : 0;
    ped->m_nPhysicalFlags.bNotDamagedByMelee = invincible ? 1 : 0;
    ped->m_nPhysicalFlags.bIgnoresExplosions = invincible ? 1 : 0;
}

void ApplyVehicleProofs(CVehicle *veh, bool invincible)
{
    if (!veh)
        return;
    veh->m_nPhysicalFlags.bNotDamagedByBullets = invincible ? 1 : 0;
    veh->m_nPhysicalFlags.bNotDamagedByFlames = invincible ? 1 : 0;
    veh->m_nPhysicalFlags.bNotDamagedByCollisions = invincible ? 1 : 0;
    veh->m_nPhysicalFlags.bNotDamagedByMelee = invincible ? 1 : 0;
    veh->m_nPhysicalFlags.bIgnoresExplosions = invincible ? 1 : 0;
}

void ExecuteAction(int action, int arg)
{
    CPlayerPed *ped = FindPlayerPed();
    CPlayerInfo &info = CWorld::Players[CWorld::PlayerInFocus];

    switch (action) {
    case TRAINER_HEALTH_ARMOR_MONEY:
        CCheat::MoneyArmourHealthCheat();
        break;

    case TRAINER_TOGGLE_GOD_MODE:
        g_godMode = !g_godMode;
        ApplyPlayerProofs(ped, g_godMode);
        info.FireProof = g_godMode;
        CleoLog("trainer: god mode %s", g_godMode ? "ON" : "OFF");
        break;

    case TRAINER_TOGGLE_INF_SPRINT:
        g_infSprint = !g_infSprint;
        info.DoesNotGetTired = g_infSprint;
        CleoLog("trainer: infinite sprint %s", g_infSprint ? "ON" : "OFF");
        break;

    case TRAINER_TOGGLE_NEVER_WANTED:
        g_neverWanted = !g_neverWanted;
        if (g_neverWanted && ped)
            ped->SetWantedLevel(0);
        CleoLog("trainer: never wanted %s", g_neverWanted ? "ON" : "OFF");
        break;

    case TRAINER_CLEAR_WANTED:
        if (ped)
            ped->SetWantedLevel(0);
        break;

    case TRAINER_WEAPONS_SET_1:
        CCheat::WeaponCheat1();
        break;

    case TRAINER_WEAPONS_SET_2:
        CCheat::WeaponCheat2();
        break;

    case TRAINER_WEAPONS_SET_3:
        CCheat::WeaponCheat3();
        break;

    case TRAINER_TOGGLE_INF_AMMO:
        g_infAmmo = !g_infAmmo;
        info.FastReload = g_infAmmo;
        CleoLog("trainer: infinite ammo / fast reload %s", g_infAmmo ? "ON" : "OFF");
        break;

    case TRAINER_REPAIR_FLIP_CAR: {
        CVehicle *veh = FindPlayerVehicle(-1, false);
        if (veh) {
            veh->Fix();
            veh->m_nHealth = 1000.0f;
            CVector pos = veh->GetPosition();
            float heading = veh->GetHeading();
            veh->SetHeading(heading);
            veh->SetPosition(pos.x, pos.y, pos.z + 0.5f);
            veh->m_vecMoveSpeed = CVector(0.0f, 0.0f, 0.0f);
            veh->m_vecTurnSpeed = CVector(0.0f, 0.0f, 0.0f);
        }
        break;
    }

    case TRAINER_TOGGLE_CAR_GOD: {
        g_carGodMode = !g_carGodMode;
        CVehicle *veh = FindPlayerVehicle(-1, false);
        if (veh)
            ApplyVehicleProofs(veh, g_carGodMode);
        CleoLog("trainer: vehicle god mode %s", g_carGodMode ? "ON" : "OFF");
        break;
    }

    case TRAINER_MAX_STATS:
        CCheat::StaminaCheat();
        CCheat::WeaponSkillsCheat();
        CCheat::VehicleSkillsCheat();
        CCheat::MuscleCheat();
        break;

    case TRAINER_GIVE_JETPACK:
        CCheat::JetpackCheat();
        break;

    case TRAINER_GIVE_PARACHUTE:
        CCheat::ParachuteCheat();
        break;

    case TRAINER_TIME_MORNING:
        g_lockedHour = 8;
        g_lockedMinute = 0;
        CClock::SetGameClock(8, 0, CClock::CurrentDay);
        break;

    case TRAINER_TIME_NOON:
        g_lockedHour = 12;
        g_lockedMinute = 0;
        CClock::SetGameClock(12, 0, CClock::CurrentDay);
        break;

    case TRAINER_TIME_DUSK:
        g_lockedHour = 21;
        g_lockedMinute = 0;
        CClock::SetGameClock(21, 0, CClock::CurrentDay);
        break;

    case TRAINER_TIME_MIDNIGHT:
        g_lockedHour = 0;
        g_lockedMinute = 0;
        CClock::SetGameClock(0, 0, CClock::CurrentDay);
        break;

    case TRAINER_TOGGLE_LOCK_TIME:
        g_lockTime = !g_lockTime;
        g_lockedHour = CClock::ms_nGameClockHours;
        g_lockedMinute = CClock::ms_nGameClockMinutes;
        CleoLog("trainer: lock time %s", g_lockTime ? "ON" : "OFF");
        break;

    case TRAINER_WEATHER_SUNNY:
        CWeather::ForceWeatherNow(0);
        break;

    case TRAINER_WEATHER_STORM:
        CWeather::ForceWeatherNow(8);
        break;

    case TRAINER_SPAWN_VEHICLE:
        if (arg > 0)
            CCheat::VehicleCheat(arg);
        break;

    default:
        break;
    }
}

} /* namespace */

extern "C" void PortCleoTrainerEnqueue(int action, int arg)
{
    pthread_mutex_lock(&g_trainerMutex);
    TrainerRequest req;
    req.action = action;
    req.arg = arg;
    g_queue.push_back(req);
    pthread_mutex_unlock(&g_trainerMutex);
}

extern "C" int PortCleoTrainerGetToggleState(int toggleId)
{
    switch (toggleId) {
    case TRAINER_TOGGLE_GOD_MODE:     return g_godMode ? 1 : 0;
    case TRAINER_TOGGLE_INF_SPRINT:   return g_infSprint ? 1 : 0;
    case TRAINER_TOGGLE_NEVER_WANTED: return g_neverWanted ? 1 : 0;
    case TRAINER_TOGGLE_INF_AMMO:     return g_infAmmo ? 1 : 0;
    case TRAINER_TOGGLE_CAR_GOD:      return g_carGodMode ? 1 : 0;
    case TRAINER_TOGGLE_LOCK_TIME:    return g_lockTime ? 1 : 0;
    default:                          return 0;
    }
}

extern "C" void PortCleoTrainerTick(void)
{
    std::vector<TrainerRequest> local;
    pthread_mutex_lock(&g_trainerMutex);
    if (!g_queue.empty()) {
        local.swap(g_queue);
    }
    pthread_mutex_unlock(&g_trainerMutex);

    for (size_t i = 0; i < local.size(); i++)
        ExecuteAction(local[i].action, local[i].arg);

    CPlayerPed *ped = FindPlayerPed();
    CPlayerInfo &info = CWorld::Players[CWorld::PlayerInFocus];

    if (g_godMode && ped) {
        ApplyPlayerProofs(ped, true);
        info.FireProof = true;
        if (ped->m_nHealth < info.MaxHealth)
            ped->m_nHealth = (float)info.MaxHealth;
    }
    if (g_infSprint) {
        info.DoesNotGetTired = true;
    }
    if (g_neverWanted && ped) {
        ped->SetWantedLevel(0);
    }
    if (g_infAmmo && ped) {
        info.FastReload = true;
        int slot = ped->m_nCurrentWeapon;
        if (slot >= 0 && slot < 13 && ped->m_WeaponSlots[slot].m_nAmmoTotal < 999) {
            ped->m_WeaponSlots[slot].m_nAmmoTotal = 999;
        }
    }
    if (g_carGodMode) {
        CVehicle *veh = FindPlayerVehicle(-1, false);
        if (veh) {
            ApplyVehicleProofs(veh, true);
            if (veh->m_nHealth < 1000.0f)
                veh->m_nHealth = 1000.0f;
        }
    }
    if (g_lockTime) {
        CClock::SetGameClock(g_lockedHour, g_lockedMinute, CClock::CurrentDay);
    }
}
