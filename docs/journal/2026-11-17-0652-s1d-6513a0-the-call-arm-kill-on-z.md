# 2026-11-17: s1d, 6513a0's z piece and the call arm's kill

**Done:** CTaskUtilityLineUpPedWithCar::ProcessPed (6513a0) is unchanged (54 in the `try-func --diff` sequence count),
notes only. #3009's requirement is now explained and narrowed with constsplit's split log plus a new kill-tuple hook.

**Learned:** with Android's `= vecOffset` copy, z's piece has no read in the GetPositionToOpenCarDoor arm because a
kill right after its def there ends it (2 reads, weight 0; x and y have 3, weight 2). The call causes it (an inline
getter in that arm gives z weight 2). One more integer read of vecOffset.z in the other arm or the copy block gives
z eax with pAnim still 32. The only no-code form found, the copy into vecRoadHeight in each arm, gives every register
round both calls (stack-masked 53 -> 42) but costs the frame (vecRoadHeight's slot 39, vecOffset's 34), so it isn't the
original's. Symptom file 2026-11-17-0652-*.

**Not kept / no change:** self-copies, reference alias, six copy spellings, float reads of z, removing z's later float
uses, the water block's statements reordered or rewritten, the bike test reordered, `?:` copies (pAnim 30).

**Next:** a no-code integer read of vecOffset.z ahead of the bike test that adds no frame reference to vecRoadHeight,
plus vecOffset's frame reference; or what makes the call arm's kill include z but not x and y (helpers/s1d killhook.py
logs every kill insertion with its caller and set; the B81 kill is not the call's own 202 kill, its line is 214).
Kit: helpers/s1d/.
