# Re-rank for the 08:48 part (b) loop checks (Decider D297; written 2026-11-27T20:41:51Z from date -u)

## Filing (scripts/board/new_card.py --apply, one a minute)

| Draft | Issue | Filed (UTC) |
|---|---|---|
| 463 | #463 | 2026-11-27T20:23:57Z |
| 464 | #464 | 2026-11-27T20:25:18Z |
| 465 | #465 | 2026-11-27T20:26:38Z |
| 466 | #466 | 2026-11-27T20:28:01Z |
| 467 | #467 | 2026-11-27T20:29:22Z |
| 468 | #468 | 2026-11-27T20:30:44Z |

Every draft became the issue with its own number, so no Depends on line needed correcting.

## Placement

As for D294 and D295, the placement used rerank.plan() on a light paged read, with one gh project item-edit per change (card #462 fixes rerank.py itself). The anchor was the ranked card right before 177, which is card 166 (In Progress, rank 128).

```
2026-11-27T20:32:55Z read 308 items; ranked without Card number: []
2026-11-27T20:32:55Z anchor: card 166 (the ranked card right before 177 at rank 129)
2026-11-27T20:32:55Z plan: 160 rank changes; new cards: {"462": 129, "463": 130, "464": 132, "465": 134, "466": 131, "467": 133, "468": 135}
2026-11-27T20:40:33Z applied 160 rank changes
2026-11-27T20:41:13Z NEWCARDS {"462": 129, "463": 130, "464": 132, "465": 134, "466": 131, "467": 133, "468": 135}
2026-11-27T20:41:13Z done
```

All 160 Rank changes:

```
(008) rank 257.0 -> 263
(009) rank 258.0 -> 264
(010) rank 259.0 -> 265
(011) rank 260.0 -> 266
(012) rank 261.0 -> 267
(013) rank 190.0 -> 196
(014) rank 192.0 -> 198
(015) rank 207.0 -> 213
(017) rank 194.0 -> 200
(019) rank 191.0 -> 197
(020) rank 199.0 -> 205
(021) rank 208.0 -> 214
(022) rank 188.0 -> 194
(023) rank 201.0 -> 207
(024) rank 195.0 -> 201
(025) rank 206.0 -> 212
(026) rank 211.0 -> 217
(027) rank 196.0 -> 202
(028) rank 214.0 -> 220
(029) rank 215.0 -> 221
(030) rank 216.0 -> 222
(031) rank 219.0 -> 225
(033) rank 202.0 -> 208
(034) rank 203.0 -> 209
(035) rank 209.0 -> 215
(037) rank 253.0 -> 259
(038) rank 210.0 -> 216
(046) rank 193.0 -> 199
(052) rank 200.0 -> 206
(053) rank 185.0 -> 191
(054) rank 186.0 -> 192
(055) rank 255.0 -> 261
(056) rank 187.0 -> 193
(057) rank 256.0 -> 262
(058) rank 189.0 -> 195
(059) rank 204.0 -> 210
(060) rank 197.0 -> 203
(061) rank 212.0 -> 218
(081) rank 198.0 -> 204
(082) rank 205.0 -> 211
(083) rank 213.0 -> 219
(088) rank 254.0 -> 260
(089) rank 184.0 -> 190
(090) rank 250.0 -> 256
(091) rank 251.0 -> 257
(092) rank 252.0 -> 258
(106) rank 245.0 -> 251
(107) rank 169.0 -> 175
(108) rank 170.0 -> 176
(109) rank 171.0 -> 177
(115) rank 172.0 -> 178
(116) rank 173.0 -> 179
(117) rank 174.0 -> 180
(118) rank 175.0 -> 181
(119) rank 246.0 -> 252
(120) rank 176.0 -> 182
(121) rank 248.0 -> 254
(122) rank 249.0 -> 255
(123) rank 177.0 -> 183
(124) rank 178.0 -> 184
(125) rank 179.0 -> 185
(126) rank 180.0 -> 186
(127) rank 181.0 -> 187
(128) rank 182.0 -> 188
(129) rank 183.0 -> 189
(130) rank 247.0 -> 253
(134) rank 158.0 -> 164
(140) rank 163.0 -> 169
(143) rank 164.0 -> 170
(144) rank 165.0 -> 171
(145) rank 154.0 -> 160
(146) rank 155.0 -> 161
(147) rank 156.0 -> 162
(148) rank 157.0 -> 163
(149) rank 159.0 -> 165
(150) rank 160.0 -> 166
(151) rank 161.0 -> 167
(153) rank 141.0 -> 147
(154) rank 244.0 -> 250
(155) rank 152.0 -> 158
(156) rank 220.0 -> 226
(163) rank 137.0 -> 143
(164) rank 139.0 -> 145
(177) rank 129.0 -> 136
(180) rank 134.0 -> 140
(181) rank 135.0 -> 141
(182) rank 138.0 -> 144
(183) rank 243.0 -> 249
(184) rank 140.0 -> 146
(185) rank 142.0 -> 148
(187) rank 136.0 -> 142
(188) rank 143.0 -> 149
(192) rank 242.0 -> 248
(200) rank 133.0 -> 139
(204) rank 153.0 -> 159
(231) rank 240.0 -> 246
(252) rank 236.0 -> 242
(253) rank 237.0 -> 243
(254) rank 239.0 -> 245
(258) rank 232.0 -> 238
(268) rank 233.0 -> 239
(274) rank 235.0 -> 241
(281) rank 241.0 -> 247
(283) rank 238.0 -> 244
(289) rank 162.0 -> 168
(291) rank 234.0 -> 240
(295) rank 217.0 -> 223
(296) rank 218.0 -> 224
(302) rank 222.0 -> 228
(304) rank 221.0 -> 227
(305) rank 225.0 -> 231
(306) rank 231.0 -> 237
(308) rank 229.0 -> 235
(309) rank 230.0 -> 236
(310) rank 228.0 -> 234
(311) rank 227.0 -> 233
(312) rank 226.0 -> 232
(316) rank 223.0 -> 229
(317) rank 224.0 -> 230
(325) rank 151.0 -> 157
(344) rank 144.0 -> 150
(345) rank 146.0 -> 152
(346) rank 147.0 -> 153
(347) rank 148.0 -> 154
(348) rank 149.0 -> 155
(349) rank 150.0 -> 156
(352) rank 264.0 -> 270
(353) rank 265.0 -> 271
(357) rank 266.0 -> 272
(360) rank 145.0 -> 151
(372) rank 271.0 -> 277
(373) rank 272.0 -> 278
(422) rank 262.0 -> 268
(430) rank 263.0 -> 269
(442) rank 277.0 -> 283
(443) rank 278.0 -> 284
(444) rank 279.0 -> 285
(446) rank 130.0 -> 137
(447) rank 131.0 -> 138
(448) rank 167.0 -> 173
(449) rank 168.0 -> 174
(450) rank 166.0 -> 172
(451) rank 270.0 -> 276
(452) rank 267.0 -> 273
(453) rank 276.0 -> 282
(454) rank 281.0 -> 287
(455) rank 282.0 -> 288
(456) rank 273.0 -> 279
(457) rank 268.0 -> 274
(458) rank 269.0 -> 275
(459) rank 275.0 -> 281
(460) rank 274.0 -> 280
(461) rank 280.0 -> 286
(462) rank 132.0 -> 129
(463) rank None -> 130
(464) rank None -> 132
(465) rank None -> 134
(466) rank None -> 131
(467) rank None -> 133
(468) rank None -> 135
```

## Top-5 Ready after the re-rank (live board, 20:41:13Z)

1. card 462 (rank 129): (462) rerank.py places cards even when a ranked item has no Card number, and reads the board without card bodies
2. card 463 (rank 130): (463) Every retro written from now on lists each follow-up as a #id or "none: reason", and a checker refuses a retro that does not
3. card 466 (rank 131): (466) A retro's process improvement pick names a numbered Decider with a counted tally, or says none with a reason
4. card 464 (rank 132): (464) A retro is not complete until its commit is reachable from origin/main, checked from the local remote-tracking ref without the network
5. card 467 (rank 133): (467) The kickoff refuses unless a re-rank note was committed in or after the previous retro's commit

The board archive (board/) was regenerated with scripts/board/generate_archive.py --apply.
