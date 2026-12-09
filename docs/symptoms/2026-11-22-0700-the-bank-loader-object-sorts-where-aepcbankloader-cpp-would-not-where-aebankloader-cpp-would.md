# The bank loader object sorts where AEPCBankLoader.cpp would, not where AEBankLoader.cpp would

Family: tools

**Symptom:** the original interleaves AEBankLoader.cpp's and AEMP3BankLoader.cpp's functions (#3751): CAEBankLoader's
from 4dfb10 to 4e01e0, six CAEMP3BankLoader ones (4e0220-4e0400), UpdateVirtualChannels and LoadBankSlotFile (4e0450,
4e0590), LoadSoundBank and LoadSound (4e0670, 4e07a0), Initialise (4e08f0), then CAETrackLoader from 4e0930. LINK puts
each object's code in one run, so the question is which file, or files, it came from. No source was changed for this.

**What was found:**
- *It's one object.* Two files can't give this interleaving under LINK. Inline copies can't explain it either: the
  eight are called from AEAudioHardwarePC.cpp, an earlier object, which calls them rather than inlining them, so if
  they were header inlines LINK would take AEAudioHardwarePC.cpp's copies.
- *The compile test.* The 21 functions were put in one scratch file in two orders: by address, and in Android's order
  for CAEBankLoader's own functions (ctor, dtor, Initialise, then the rest) with PC's in their address places. Both
  orders come out of cl 13 (/Zd, as tools/reorder.py reads it) in exactly the original's order. In Android's order,
  Initialise is held back to last because it waits for InitialiseBankRequests and LoadBankSlotFile. 20 of the 21
  compile to the bytes they have today. The exception is LoadSoundBank: with GetBankLookup visible, cl 13 inlines it,
  where the original calls 4e01b0. LoadSound still calls it. Six plain GetBankLookup forms were tried (ours and five
  others), and every one inlined it. Android's form (`if (m_bInitialised) { if (BankID < m_nBankCount) return ...; }
  return NULL;`) keeps the call, but GetBankLookup's own two exits then come out the other way round. So no tried form
  reproduces the whole object yet.
- *Object order.* The original's objects are in case-insensitive alphabetical order within the folder, as a VS
  project filter lists them. The Audio run goes AEAmbienceTrackManager, AEAudioChannel, AEAudioEntity,
  AEAudioHardwarePC, AEAudioUtility, AECollisionAudioEntity, ... AEFrontendAudioEntity, then this object, then
  CAETrackLoader's, then AEPedAudioEntity. UserTracks.cpp sits between AETwinLoopSoundManager and AEVehicleAudioEntity,
  where libGTASA's AEUserRadioTrackManager.cpp sorts. AEBankLoader.cpp's own slot, between AEAudioUtility (4d9c10-4d9fa0)
  and AECollisionAudioEntity, has no code.
- *Data.* `.rdata` is in the same order: AEAudioUtility (85f084), AECollisionAudioEntity (85f090), ...
  AEGlobalWeaponAudioEntity (85f108). Then come this object's four strings (BANKLKUP, `AUDIO\SFX\`, PAKFILES and
  BANKSLOT, 85f118-85f178), then CAETrackLoader's object, which starts with Camera.h's MAX_HORIZ_MOUSE_ACCEL (85f178)
  and holds STRMPAKS, TRAKLKUP and `AUDIO\STREAMS\`, then AEPedAudioEntity (85f1cc). The eight functions reference no
  string, constant, static or EH table, so the data doesn't place them. CAEBankLoader's strings are in the late slot.
  The bank object has no header constant, so its file doesn't include Camera.h. CAETrackLoader's EH tables (893278,
  89329c) are its own.
- *libGTASA's units.* Its Audio units include AEBankLoader.cpp, AEMP3BankLoader.cpp and AEMP3TrackLoader.cpp, and also
  AEPCBankLoader.cpp and AEPCTrackLoader.cpp. Those two have no code, and their DWARF has only the C library's types, so
  everything in them is under a PC define. `AEPCB` and `AEPCT` sort after AEGlobalWeaponAudioEntity and before
  AEPedAudioEntity (`c` < `e`), exactly the two slots the bank and track objects take.
- *Class evidence.* CAEAudioHardware::Initialise does `new` of 0x6e4 bytes and calls 4dfb10 directly (4d9968), and
  Terminate calls 4dfb20 and then operator delete (4d9800). That's one constructor and one destructor, with no vtable,
  no scalar deleting destructor, no `this` adjustment and no RTTI. The exe's strings name no loader class. A derived
  class whose constructor and destructor are implicit and inlined would give the same calls, so the code alone can't
  tell one class from two.

**Conclusion:** one object, from a file that sorts between AEGlobalWeaponAudioEntity.cpp and AEPedAudioEntity.cpp,
most likely PC's AEPCBankLoader.cpp. It holds every function we file under CAEBankLoader and CAEMP3BankLoader.
CAETrackLoader is the next object, most likely AEPCTrackLoader.cpp. Which class name PC used isn't known (libGTASA's
units are empty, and the exe has no names). The code fits one class whose members are all defined in that file.
Splitting CAEBankLoader's functions between AEBankLoader.cpp and AEPCBankLoader.cpp would need two objects, and the
layout rules that out. Two classes in that one file can't be ruled out. Nothing was moved: LoadSoundBank's inlining of
GetBankLookup still needs a form that keeps both functions' bytes.

**Try:** before moving functions between files to fix LINK's runs, read the object's place in the alphabetical order
and its `.rdata` block's place. libGTASA's code-less units give PC file names that Android's tree doesn't have.
