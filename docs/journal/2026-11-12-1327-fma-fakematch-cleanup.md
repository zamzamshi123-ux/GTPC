# FAKEMATCH cleanup, list A (fma)

Cheap check (Android's form, then a handful of natural variants) on the FAKEMATCH issues of list A outside units that
open PRs touch. Resolved: #1897 (`pVehicle->GetMatrix()` in each case instead of block-scoped matrix references; the
allocating getter matches), #1166 (the four rectangle products bracketed instead of one `(float)` cast; listing
identical), #410 (Android's SetCursor with the quotient bracketed), #800/#687 shininess locals (GetfShininess's product
bracketed in the header; the other #800/#687 workarounds stay), #907 (plain DotProduct once #1988's bracketed DotProduct
was on main).

Tried without a natural match (details on each issue): #1878, #1807, #1803 (QuadTree, skidmarks, osw), #1790, #1746,
#1273, #1196, #1120, #1082, #1058, #868, #532, #1587, #1261, #1153, #534, #663, #586, #1212, #791, #1691 (pipeline part),
#1684, #1712. Several x87 term-order ties (#1587, #1261, #1153) don't move with the valued-locals probe, parentheses
search or #1988's header. #534 and #586 match with a plainer local (`return (Heading * 180.0f / PI);`,
`float fAngle = m_fAngle + m_fAngVel;`) but still need the local, so they stay tagged.
