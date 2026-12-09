# CEventCreatePartnerTask's deleting destructor, PedGroup.cpp's copy (#238)

**Done:** CEventCreatePartnerTask's deleting destructor (5f6300, labelled `CEvent_86C6D0__scalar_destructor`), which
PedGroup.cpp already emits as `??_GCEventCreatePartnerTask@@UAEPAXI@Z`, compares byte for byte and is accepted from there
with no new source. #1367 had compared it as `??1`, which has no exception handling.

**Left:** the rest of #238, as before.
