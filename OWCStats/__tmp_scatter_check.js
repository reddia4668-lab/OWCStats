
    const TEAM_COLORS = {"ZETA DIVISION": "#CEFF00", "Team Falcons": "#02BD70", "Crazy Raccoon": "#E11919", "T1": "#E2012D", "Cheeseburger": "#FFBE17", "ONSIDE GAMING": "#E2E319", "ZAN Esports": "#828493", "Poker Face": "#501F64", "New Era": "#1A1662"};
    const METRICS = [{"key": "dmg_per_10", "label": "DMG/10", "title": "DAMAGE per 10 min."}, {"key": "heal_per_10", "label": "H/10", "title": "HEALING per 10 min."}, {"key": "elim_per_10", "label": "E/10", "title": "KILLS per 10 min."}, {"key": "assist_per_10", "label": "A/10", "title": "ASSISTS per 10 min."}, {"key": "death_per_10", "label": "D/10", "title": "DEATHS per 10 min."}, {"key": "ed_ratio", "label": "E/D", "title": "KILLS per LIFE"}, {"key": "mit_per_10", "label": "MIT/10", "title": "MITIGATION per 10 min."}];
    const ROLE_ORDER = ["Support", "DPS", "Tank"];
    const DEFAULT_METRIC_PAIR = {"Support": {"x": "dmg_per_10", "y": "heal_per_10"}, "DPS": {"x": "dmg_per_10", "y": "ed_ratio"}, "Tank": {"x": "dmg_per_10", "y": "elim_per_10"}};
    const ROLE_ROWS = {"Support": [{"team": "Cheeseburger", "player": "Faith", "appearances": 32, "minutes": 319.85, "elims": 255, "assists": 284, "deaths": 138, "damage": 94649, "healing": 220393, "mitigation": 68077, "elim_per_10": 7.97, "assist_per_10": 8.88, "death_per_10": 4.31, "dmg_per_10": 2959.17, "heal_per_10": 6890.51, "mit_per_10": 2128.4, "ed_ratio": 1.85}, {"team": "Cheeseburger", "player": "WoochaN", "appearances": 32, "minutes": 319.85, "elims": 260, "assists": 302, "deaths": 158, "damage": 150773, "healing": 266410, "mitigation": 14895, "elim_per_10": 8.13, "assist_per_10": 9.44, "death_per_10": 4.94, "dmg_per_10": 4713.87, "heal_per_10": 8329.22, "mit_per_10": 465.69, "ed_ratio": 1.65}, {"team": "Crazy Raccoon", "player": "CH0R0NG", "appearances": 39, "minutes": 450.43, "elims": 629, "assists": 702, "deaths": 213, "damage": 185678, "healing": 337681, "mitigation": 73157, "elim_per_10": 13.96, "assist_per_10": 15.58, "death_per_10": 4.73, "dmg_per_10": 4122.21, "heal_per_10": 7496.8, "mit_per_10": 1624.15, "ed_ratio": 2.95}, {"team": "Crazy Raccoon", "player": "vigilante", "appearances": 39, "minutes": 450.43, "elims": 546, "assists": 735, "deaths": 216, "damage": 181302, "healing": 467204, "mitigation": 6908, "elim_per_10": 12.12, "assist_per_10": 16.32, "death_per_10": 4.8, "dmg_per_10": 4025.06, "heal_per_10": 10372.32, "mit_per_10": 153.36, "ed_ratio": 2.53}, {"team": "New Era", "player": "MCD", "appearances": 18, "minutes": 165.32, "elims": 74, "assists": 112, "deaths": 107, "damage": 78354, "healing": 138934, "mitigation": 14188, "elim_per_10": 4.48, "assist_per_10": 6.77, "death_per_10": 6.47, "dmg_per_10": 4739.63, "heal_per_10": 8404.11, "mit_per_10": 858.23, "ed_ratio": 0.69}, {"team": "New Era", "player": "Secret", "appearances": 24, "minutes": 213.48, "elims": 80, "assists": 154, "deaths": 152, "damage": 67242, "healing": 185534, "mitigation": 38675, "elim_per_10": 3.75, "assist_per_10": 7.21, "death_per_10": 7.12, "dmg_per_10": 3149.75, "heal_per_10": 8690.79, "mit_per_10": 1811.62, "ed_ratio": 0.53}, {"team": "New Era", "player": "Yate", "appearances": 6, "minutes": 48.17, "elims": 27, "assists": 40, "deaths": 30, "damage": 10193, "healing": 44901, "mitigation": 6335, "elim_per_10": 5.61, "assist_per_10": 8.3, "death_per_10": 6.23, "dmg_per_10": 2116.19, "heal_per_10": 9322.0, "mit_per_10": 1315.22, "ed_ratio": 0.9}, {"team": "ONSIDE GAMING", "player": "IRONY", "appearances": 44, "minutes": 486.32, "elims": 398, "assists": 707, "deaths": 254, "damage": 198114, "healing": 542507, "mitigation": 7789, "elim_per_10": 8.18, "assist_per_10": 14.54, "death_per_10": 5.22, "dmg_per_10": 4073.77, "heal_per_10": 11155.43, "mit_per_10": 160.16, "ed_ratio": 1.57}, {"team": "ONSIDE GAMING", "player": "OPENER", "appearances": 44, "minutes": 486.32, "elims": 444, "assists": 630, "deaths": 265, "damage": 166412, "healing": 384841, "mitigation": 103119, "elim_per_10": 9.13, "assist_per_10": 12.95, "death_per_10": 5.45, "dmg_per_10": 3421.89, "heal_per_10": 7913.38, "mit_per_10": 2120.41, "ed_ratio": 1.68}, {"team": "Poker Face", "player": "CARU", "appearances": 29, "minutes": 309.7, "elims": 192, "assists": 358, "deaths": 193, "damage": 87794, "healing": 282653, "mitigation": 7494, "elim_per_10": 6.2, "assist_per_10": 11.56, "death_per_10": 6.23, "dmg_per_10": 2834.81, "heal_per_10": 9126.67, "mit_per_10": 241.98, "ed_ratio": 0.99}, {"team": "Poker Face", "player": "Sp1nel", "appearances": 3, "minutes": 30.12, "elims": 25, "assists": 40, "deaths": 26, "damage": 10350, "healing": 20876, "mitigation": 10177, "elim_per_10": 8.3, "assist_per_10": 13.28, "death_per_10": 8.63, "dmg_per_10": 3436.63, "heal_per_10": 6931.7, "mit_per_10": 3379.19, "ed_ratio": 0.96}, {"team": "Poker Face", "player": "TenTen", "appearances": 26, "minutes": 279.58, "elims": 232, "assists": 270, "deaths": 158, "damage": 103092, "healing": 191201, "mitigation": 23293, "elim_per_10": 8.3, "assist_per_10": 9.66, "death_per_10": 5.65, "dmg_per_10": 3687.34, "heal_per_10": 6838.78, "mit_per_10": 833.13, "ed_ratio": 1.47}, {"team": "T1", "player": "Bliss", "appearances": 33, "minutes": 358.27, "elims": 490, "assists": 527, "deaths": 143, "damage": 132681, "healing": 246267, "mitigation": 61980, "elim_per_10": 13.68, "assist_per_10": 14.71, "death_per_10": 3.99, "dmg_per_10": 3703.42, "heal_per_10": 6873.85, "mit_per_10": 1730.0, "ed_ratio": 3.43}, {"team": "T1", "player": "skewed", "appearances": 33, "minutes": 358.27, "elims": 428, "assists": 672, "deaths": 135, "damage": 157841, "healing": 394496, "mitigation": 4995, "elim_per_10": 11.95, "assist_per_10": 18.76, "death_per_10": 3.77, "dmg_per_10": 4405.69, "heal_per_10": 11011.24, "mit_per_10": 139.42, "ed_ratio": 3.17}, {"team": "Team Falcons", "player": "ChiYo", "appearances": 39, "minutes": 444.78, "elims": 623, "assists": 683, "deaths": 230, "damage": 182948, "healing": 374525, "mitigation": 86113, "elim_per_10": 14.01, "assist_per_10": 15.36, "death_per_10": 5.17, "dmg_per_10": 4113.19, "heal_per_10": 8420.39, "mit_per_10": 1936.07, "ed_ratio": 2.71}, {"team": "Team Falcons", "player": "Fielder", "appearances": 39, "minutes": 444.78, "elims": 458, "assists": 853, "deaths": 248, "damage": 166574, "healing": 521500, "mitigation": 7682, "elim_per_10": 10.3, "assist_per_10": 19.18, "death_per_10": 5.58, "dmg_per_10": 3745.06, "heal_per_10": 11724.81, "mit_per_10": 172.71, "ed_ratio": 1.85}, {"team": "ZAN Esports", "player": "Havira", "appearances": 1, "minutes": 15.35, "elims": 8, "assists": 18, "deaths": 7, "damage": 2972, "healing": 14538, "mitigation": 662, "elim_per_10": 5.21, "assist_per_10": 11.73, "death_per_10": 4.56, "dmg_per_10": 1936.16, "heal_per_10": 9471.01, "mit_per_10": 431.27, "ed_ratio": 1.14}, {"team": "ZAN Esports", "player": "KIVIS", "appearances": 33, "minutes": 360.08, "elims": 396, "assists": 509, "deaths": 185, "damage": 178938, "healing": 332086, "mitigation": 4719, "elim_per_10": 11.0, "assist_per_10": 14.14, "death_per_10": 5.14, "dmg_per_10": 4969.35, "heal_per_10": 9222.48, "mit_per_10": 131.05, "ed_ratio": 2.14}, {"team": "ZAN Esports", "player": "YangJun", "appearances": 32, "minutes": 344.73, "elims": 361, "assists": 407, "deaths": 168, "damage": 111704, "healing": 258856, "mitigation": 52344, "elim_per_10": 10.47, "assist_per_10": 11.81, "death_per_10": 4.87, "dmg_per_10": 3240.3, "heal_per_10": 7508.88, "mit_per_10": 1518.39, "ed_ratio": 2.15}, {"team": "ZETA DIVISION", "player": "Shu", "appearances": 41, "minutes": 477.58, "elims": 564, "assists": 724, "deaths": 260, "damage": 239721, "healing": 393500, "mitigation": 25095, "elim_per_10": 11.81, "assist_per_10": 15.16, "death_per_10": 5.44, "dmg_per_10": 5019.46, "heal_per_10": 8239.4, "mit_per_10": 525.46, "ed_ratio": 2.17}, {"team": "ZETA DIVISION", "player": "Viol2t", "appearances": 41, "minutes": 477.58, "elims": 752, "assists": 651, "deaths": 244, "damage": 271839, "healing": 375654, "mitigation": 56021, "elim_per_10": 15.75, "assist_per_10": 13.63, "death_per_10": 5.11, "dmg_per_10": 5691.97, "heal_per_10": 7865.73, "mit_per_10": 1173.01, "ed_ratio": 3.08}], "DPS": [{"team": "Cheeseburger", "player": "Argon", "appearances": 31, "minutes": 304.7, "elims": 351, "assists": 15, "deaths": 173, "damage": 218690, "healing": 4463, "mitigation": 7260, "elim_per_10": 11.52, "assist_per_10": 0.49, "death_per_10": 5.68, "dmg_per_10": 7177.22, "heal_per_10": 146.47, "mit_per_10": 238.27, "ed_ratio": 2.03}, {"team": "Cheeseburger", "player": "Jamelgong", "appearances": 3, "minutes": 35.22, "elims": 39, "assists": 4, "deaths": 24, "damage": 25170, "healing": 1696, "mitigation": 4667, "elim_per_10": 11.07, "assist_per_10": 1.14, "death_per_10": 6.81, "dmg_per_10": 7147.18, "heal_per_10": 481.59, "mit_per_10": 1325.22, "ed_ratio": 1.62}, {"team": "Cheeseburger", "player": "Zesin", "appearances": 30, "minutes": 299.78, "elims": 309, "assists": 28, "deaths": 205, "damage": 266130, "healing": 9937, "mitigation": 11249, "elim_per_10": 10.31, "assist_per_10": 0.93, "death_per_10": 6.84, "dmg_per_10": 8877.41, "heal_per_10": 331.47, "mit_per_10": 375.24, "ed_ratio": 1.51}, {"team": "Crazy Raccoon", "player": "HeeSang", "appearances": 36, "minutes": 414.65, "elims": 738, "assists": 86, "deaths": 192, "damage": 345148, "healing": 10825, "mitigation": 36197, "elim_per_10": 17.8, "assist_per_10": 2.07, "death_per_10": 4.63, "dmg_per_10": 8323.84, "heal_per_10": 261.06, "mit_per_10": 872.95, "ed_ratio": 3.84}, {"team": "Crazy Raccoon", "player": "LIP", "appearances": 4, "minutes": 50.93, "elims": 82, "assists": 3, "deaths": 27, "damage": 49471, "healing": 604, "mitigation": 2411, "elim_per_10": 16.1, "assist_per_10": 0.59, "death_per_10": 5.3, "dmg_per_10": 9712.88, "heal_per_10": 118.59, "mit_per_10": 473.36, "ed_ratio": 3.04}, {"team": "Crazy Raccoon", "player": "Stalk3r", "appearances": 38, "minutes": 435.28, "elims": 828, "assists": 39, "deaths": 221, "damage": 444371, "healing": 14092, "mitigation": 21200, "elim_per_10": 19.02, "assist_per_10": 0.9, "death_per_10": 5.08, "dmg_per_10": 10208.77, "heal_per_10": 323.74, "mit_per_10": 487.04, "ed_ratio": 3.75}, {"team": "New Era", "player": "D0D0", "appearances": 24, "minutes": 213.48, "elims": 170, "assists": 7, "deaths": 168, "damage": 129238, "healing": 3784, "mitigation": 19943, "elim_per_10": 7.96, "assist_per_10": 0.33, "death_per_10": 7.87, "dmg_per_10": 6053.77, "heal_per_10": 177.25, "mit_per_10": 934.17, "ed_ratio": 1.01}, {"team": "New Era", "player": "perr", "appearances": 24, "minutes": 213.48, "elims": 162, "assists": 4, "deaths": 152, "damage": 187085, "healing": 7190, "mitigation": 1439, "elim_per_10": 7.59, "assist_per_10": 0.19, "death_per_10": 7.12, "dmg_per_10": 8763.44, "heal_per_10": 336.79, "mit_per_10": 67.41, "ed_ratio": 1.07}, {"team": "ONSIDE GAMING", "player": "Kilo", "appearances": 44, "minutes": 486.32, "elims": 738, "assists": 14, "deaths": 329, "damage": 500751, "healing": 20204, "mitigation": 18098, "elim_per_10": 15.18, "assist_per_10": 0.29, "death_per_10": 6.77, "dmg_per_10": 10296.81, "heal_per_10": 415.45, "mit_per_10": 372.14, "ed_ratio": 2.24}, {"team": "ONSIDE GAMING", "player": "SP1NT", "appearances": 44, "minutes": 486.32, "elims": 700, "assists": 78, "deaths": 279, "damage": 384747, "healing": 11981, "mitigation": 34392, "elim_per_10": 14.39, "assist_per_10": 1.6, "death_per_10": 5.74, "dmg_per_10": 7911.45, "heal_per_10": 246.36, "mit_per_10": 707.19, "ed_ratio": 2.51}, {"team": "Poker Face", "player": "D4RT", "appearances": 29, "minutes": 309.7, "elims": 419, "assists": 36, "deaths": 193, "damage": 214380, "healing": 8171, "mitigation": 17397, "elim_per_10": 13.53, "assist_per_10": 1.16, "death_per_10": 6.23, "dmg_per_10": 6922.18, "heal_per_10": 263.84, "mit_per_10": 561.74, "ed_ratio": 2.17}, {"team": "Poker Face", "player": "M1NUT2", "appearances": 29, "minutes": 309.7, "elims": 380, "assists": 15, "deaths": 232, "damage": 300456, "healing": 12068, "mitigation": 16626, "elim_per_10": 12.27, "assist_per_10": 0.48, "death_per_10": 7.49, "dmg_per_10": 9701.52, "heal_per_10": 389.67, "mit_per_10": 536.84, "ed_ratio": 1.64}, {"team": "T1", "player": "Proud", "appearances": 33, "minutes": 358.27, "elims": 729, "assists": 0, "deaths": 185, "damage": 396066, "healing": 15606, "mitigation": 2075, "elim_per_10": 20.35, "assist_per_10": 0.0, "death_per_10": 5.16, "dmg_per_10": 11055.06, "heal_per_10": 435.6, "mit_per_10": 57.92, "ed_ratio": 3.94}, {"team": "T1", "player": "ZEST", "appearances": 33, "minutes": 358.27, "elims": 657, "assists": 64, "deaths": 164, "damage": 268347, "healing": 6380, "mitigation": 30252, "elim_per_10": 18.34, "assist_per_10": 1.79, "death_per_10": 4.58, "dmg_per_10": 7490.15, "heal_per_10": 178.08, "mit_per_10": 844.4, "ed_ratio": 4.01}, {"team": "Team Falcons", "player": "Checkmate", "appearances": 39, "minutes": 444.78, "elims": 781, "assists": 118, "deaths": 268, "damage": 351248, "healing": 13116, "mitigation": 77985, "elim_per_10": 17.56, "assist_per_10": 2.65, "death_per_10": 6.03, "dmg_per_10": 7897.06, "heal_per_10": 294.89, "mit_per_10": 1753.33, "ed_ratio": 2.91}, {"team": "Team Falcons", "player": "MER1T", "appearances": 39, "minutes": 444.78, "elims": 863, "assists": 51, "deaths": 272, "damage": 487843, "healing": 18549, "mitigation": 36238, "elim_per_10": 19.4, "assist_per_10": 1.15, "death_per_10": 6.12, "dmg_per_10": 10968.11, "heal_per_10": 417.03, "mit_per_10": 814.73, "ed_ratio": 3.17}, {"team": "ZAN Esports", "player": "A1IEN", "appearances": 27, "minutes": 296.98, "elims": 498, "assists": 10, "deaths": 172, "damage": 298310, "healing": 7867, "mitigation": 4751, "elim_per_10": 16.77, "assist_per_10": 0.34, "death_per_10": 5.79, "dmg_per_10": 10044.67, "heal_per_10": 264.9, "mit_per_10": 159.98, "ed_ratio": 2.9}, {"team": "ZAN Esports", "player": "Becky", "appearances": 33, "minutes": 360.08, "elims": 566, "assists": 46, "deaths": 210, "damage": 267401, "healing": 8103, "mitigation": 25680, "elim_per_10": 15.72, "assist_per_10": 1.28, "death_per_10": 5.83, "dmg_per_10": 7426.09, "heal_per_10": 225.03, "mit_per_10": 713.17, "ed_ratio": 2.7}, {"team": "ZAN Esports", "player": "probe", "appearances": 6, "minutes": 63.1, "elims": 105, "assists": 0, "deaths": 37, "damage": 66479, "healing": 4215, "mitigation": 0, "elim_per_10": 16.64, "assist_per_10": 0.0, "death_per_10": 5.86, "dmg_per_10": 10535.5, "heal_per_10": 667.99, "mit_per_10": 0.0, "ed_ratio": 2.84}, {"team": "ZETA DIVISION", "player": "knife", "appearances": 41, "minutes": 477.58, "elims": 898, "assists": 88, "deaths": 291, "damage": 468433, "healing": 20465, "mitigation": 51500, "elim_per_10": 18.8, "assist_per_10": 1.84, "death_per_10": 6.09, "dmg_per_10": 9808.4, "heal_per_10": 428.51, "mit_per_10": 1078.35, "ed_ratio": 3.09}, {"team": "ZETA DIVISION", "player": "Proper", "appearances": 41, "minutes": 477.58, "elims": 946, "assists": 71, "deaths": 199, "damage": 409759, "healing": 9102, "mitigation": 23632, "elim_per_10": 19.81, "assist_per_10": 1.49, "death_per_10": 4.17, "dmg_per_10": 8579.84, "heal_per_10": 190.58, "mit_per_10": 494.82, "ed_ratio": 4.75}], "Tank": [{"team": "Cheeseburger", "player": "FARMER", "appearances": 15, "minutes": 150.25, "elims": 198, "assists": 54, "deaths": 103, "damage": 132184, "healing": 26524, "mitigation": 142454, "elim_per_10": 13.18, "assist_per_10": 3.59, "death_per_10": 6.86, "dmg_per_10": 8797.6, "heal_per_10": 1765.32, "mit_per_10": 9481.13, "ed_ratio": 1.92}, {"team": "Cheeseburger", "player": "SeungAn", "appearances": 17, "minutes": 169.6, "elims": 179, "assists": 86, "deaths": 83, "damage": 127028, "healing": 19628, "mitigation": 180779, "elim_per_10": 10.55, "assist_per_10": 5.07, "death_per_10": 4.89, "dmg_per_10": 7489.86, "heal_per_10": 1157.31, "mit_per_10": 10659.14, "ed_ratio": 2.16}, {"team": "Crazy Raccoon", "player": "JunBin", "appearances": 14, "minutes": 141.6, "elims": 231, "assists": 76, "deaths": 64, "damage": 119722, "healing": 18512, "mitigation": 117338, "elim_per_10": 16.31, "assist_per_10": 5.37, "death_per_10": 4.52, "dmg_per_10": 8454.94, "heal_per_10": 1307.34, "mit_per_10": 8286.58, "ed_ratio": 3.61}, {"team": "Crazy Raccoon", "player": "MAX", "appearances": 25, "minutes": 308.83, "elims": 620, "assists": 306, "deaths": 135, "damage": 283407, "healing": 39008, "mitigation": 368668, "elim_per_10": 20.08, "assist_per_10": 9.91, "death_per_10": 4.37, "dmg_per_10": 9176.7, "heal_per_10": 1263.08, "mit_per_10": 11937.44, "ed_ratio": 4.59}, {"team": "New Era", "player": "MCD", "appearances": 6, "minutes": 48.17, "elims": 47, "assists": 25, "deaths": 35, "damage": 42035, "healing": 524, "mitigation": 37814, "elim_per_10": 9.76, "assist_per_10": 5.19, "death_per_10": 7.27, "dmg_per_10": 8726.98, "heal_per_10": 108.79, "mit_per_10": 7850.65, "ed_ratio": 1.34}, {"team": "New Era", "player": "SoLA", "appearances": 12, "minutes": 106.17, "elims": 68, "assists": 27, "deaths": 71, "damage": 70440, "healing": 21067, "mitigation": 153377, "elim_per_10": 6.41, "assist_per_10": 2.54, "death_per_10": 6.69, "dmg_per_10": 6634.85, "heal_per_10": 1984.33, "mit_per_10": 14446.81, "ed_ratio": 0.96}, {"team": "New Era", "player": "Yate", "appearances": 6, "minutes": 59.15, "elims": 34, "assists": 8, "deaths": 38, "damage": 30391, "healing": 10408, "mitigation": 26487, "elim_per_10": 5.75, "assist_per_10": 1.35, "death_per_10": 6.42, "dmg_per_10": 5137.95, "heal_per_10": 1759.59, "mit_per_10": 4477.94, "ed_ratio": 0.89}, {"team": "ONSIDE GAMING", "player": "Attack", "appearances": 44, "minutes": 486.32, "elims": 829, "assists": 285, "deaths": 255, "damage": 480641, "healing": 85595, "mitigation": 567810, "elim_per_10": 17.05, "assist_per_10": 5.86, "death_per_10": 5.24, "dmg_per_10": 9883.29, "heal_per_10": 1760.07, "mit_per_10": 11675.72, "ed_ratio": 3.25}, {"team": "Poker Face", "player": "FEARFUL", "appearances": 3, "minutes": 38.7, "elims": 46, "assists": 10, "deaths": 21, "damage": 31396, "healing": 8731, "mitigation": 44392, "elim_per_10": 11.89, "assist_per_10": 2.58, "death_per_10": 5.43, "dmg_per_10": 8112.66, "heal_per_10": 2256.07, "mit_per_10": 11470.8, "ed_ratio": 2.19}, {"team": "Poker Face", "player": "Gur3um", "appearances": 26, "minutes": 271.0, "elims": 368, "assists": 144, "deaths": 154, "damage": 217464, "healing": 35564, "mitigation": 256790, "elim_per_10": 13.58, "assist_per_10": 5.31, "death_per_10": 5.68, "dmg_per_10": 8024.5, "heal_per_10": 1312.32, "mit_per_10": 9475.65, "ed_ratio": 2.39}, {"team": "T1", "player": "DONGHAK", "appearances": 16, "minutes": 176.67, "elims": 339, "assists": 113, "deaths": 68, "damage": 143500, "healing": 29855, "mitigation": 125308, "elim_per_10": 19.19, "assist_per_10": 6.4, "death_per_10": 3.85, "dmg_per_10": 8122.64, "heal_per_10": 1689.91, "mit_per_10": 7092.9, "ed_ratio": 4.99}, {"team": "T1", "player": "Jasm1ne", "appearances": 17, "minutes": 181.6, "elims": 355, "assists": 159, "deaths": 81, "damage": 168974, "healing": 18597, "mitigation": 203545, "elim_per_10": 19.55, "assist_per_10": 8.76, "death_per_10": 4.46, "dmg_per_10": 9304.74, "heal_per_10": 1024.06, "mit_per_10": 11208.43, "ed_ratio": 4.38}, {"team": "Team Falcons", "player": "Hanbin", "appearances": 30, "minutes": 338.07, "elims": 673, "assists": 252, "deaths": 157, "damage": 273436, "healing": 53131, "mitigation": 480446, "elim_per_10": 19.91, "assist_per_10": 7.45, "death_per_10": 4.64, "dmg_per_10": 8088.23, "heal_per_10": 1571.61, "mit_per_10": 14211.58, "ed_ratio": 4.29}, {"team": "Team Falcons", "player": "SOMEONE", "appearances": 9, "minutes": 106.72, "elims": 243, "assists": 118, "deaths": 45, "damage": 84061, "healing": 8472, "mitigation": 99182, "elim_per_10": 22.77, "assist_per_10": 11.06, "death_per_10": 4.22, "dmg_per_10": 7877.02, "heal_per_10": 793.88, "mit_per_10": 9293.95, "ed_ratio": 5.4}, {"team": "ZAN Esports", "player": "HEISER", "appearances": 33, "minutes": 360.08, "elims": 608, "assists": 220, "deaths": 208, "damage": 314814, "healing": 41808, "mitigation": 344669, "elim_per_10": 16.88, "assist_per_10": 6.11, "death_per_10": 5.78, "dmg_per_10": 8742.81, "heal_per_10": 1161.06, "mit_per_10": 9571.92, "ed_ratio": 2.92}, {"team": "ZETA DIVISION", "player": "Bernar", "appearances": 24, "minutes": 287.33, "elims": 594, "assists": 259, "deaths": 145, "damage": 278588, "healing": 38631, "mitigation": 338934, "elim_per_10": 20.67, "assist_per_10": 9.01, "death_per_10": 5.05, "dmg_per_10": 9695.64, "heal_per_10": 1344.47, "mit_per_10": 11795.85, "ed_ratio": 4.1}, {"team": "ZETA DIVISION", "player": "Mealgaru", "appearances": 17, "minutes": 190.25, "elims": 400, "assists": 122, "deaths": 75, "damage": 170475, "healing": 34040, "mitigation": 139659, "elim_per_10": 21.02, "assist_per_10": 6.41, "death_per_10": 3.94, "dmg_per_10": 8960.57, "heal_per_10": 1789.22, "mit_per_10": 7340.81, "ed_ratio": 5.33}]};
    const ALL_TEAMS = ["Cheeseburger", "Crazy Raccoon", "New Era", "ONSIDE GAMING", "Poker Face", "T1", "Team Falcons", "ZAN Esports", "ZETA DIVISION"];

    const state = {
      role: "Support",
      xMetric: DEFAULT_METRIC_PAIR.Support.x,
      yMetric: DEFAULT_METRIC_PAIR.Support.y,
      teams: new Set(ALL_TEAMS)
    };

    let previousChartState = null;
    let animationFrameId = null;
    let animationVersion = 0;

    const esc = (value) => String(value)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");

    function metricMeta(key) {
      return METRICS.find((metric) => metric.key === key);
    }

    function roleRows(role = state.role) {
      return ROLE_ROWS[role] || [];
    }

    function filteredRows() {
      return roleRows().filter((row) => state.teams.has(row.team));
    }

    function formatTick(value) {
      return Math.round(value).toLocaleString("en-US");
    }

    function roundDown(value, unit) {
      return Math.floor(value / unit) * unit;
    }

    function roundUp(value, unit) {
      return Math.ceil(value / unit) * unit;
    }

    function snapUnit(maxValue) {
      if (maxValue >= 1000) return 100;
      if (maxValue >= 100) return 10;
      return 1;
    }

    function buildAxis(values) {
      const safeValues = values.length ? values : [0];
      const dataMin = Math.min(...safeValues);
      const dataMax = Math.max(...safeValues);
      const unit = snapUnit(Math.max(Math.abs(dataMin), Math.abs(dataMax)));

      let min = roundDown(dataMin, unit);
      let max = roundUp(dataMax, unit);

      if (min === max) {
        if (max === 0) {
          max = unit * 5;
        } else {
          min -= unit;
          max += unit;
        }
      }

      const span = max - min;
      let roughStep = span / 5;
      if (roughStep <= 0) roughStep = unit;

      const stepCandidates = [1, 2, 5, 10].map((multiplier) => multiplier * unit);
      let step = stepCandidates.find((candidate) => candidate >= roughStep) || stepCandidates[stepCandidates.length - 1] * 2;

      min = roundDown(min, step);
      max = roundUp(max, step);

      while ((max - min) / step < 4) {
        step = Math.max(unit, step / 2);
        if (step % unit !== 0) break;
        min = roundDown(min, step);
        max = roundUp(max, step);
      }

      const ticks = [];
      for (let value = min; value <= max + step * 0.5; value += step) {
        ticks.push(value);
      }

      return { min, max, ticks };
    }

    function scale(value, dataMin, dataMax, pixelMin, pixelMax) {
      if (dataMax === dataMin) {
        return (pixelMin + pixelMax) / 2;
      }
      const ratio = (value - dataMin) / (dataMax - dataMin);
      return pixelMin + ratio * (pixelMax - pixelMin);
    }

    function renderRoleButtons() {
      const container = document.getElementById("roleButtons");
      container.innerHTML = ROLE_ORDER.map((role) => `
        <button type="button" class="role-button ${role === state.role ? "active" : ""}" data-role="${role}">${role}</button>
      `).join("");
    }

    function renderMetricButtons(containerId, activeKey) {
      const container = document.getElementById(containerId);
      container.innerHTML = METRICS.map((metric) => `
        <button type="button" class="${metric.key === activeKey ? "active" : ""}" data-key="${metric.key}">${metric.label}</button>
      `).join("");
    }

    function renderTeamButtons() {
      const rows = roleRows();
      const container = document.getElementById("teamButtons");
      container.innerHTML = ALL_TEAMS.map((team) => {
        const count = rows.filter((row) => row.team === team).length;
        const active = state.teams.has(team);
        const color = TEAM_COLORS[team] || "#6b7280";
        return `
          <button type="button" class="team-chip ${active ? "active" : ""}" data-team="${team}">
            <span class="team-dot" style="background:${color};"></span>
            <span>${team}</span>
            <span class="team-count">${count}</span>
          </button>
        `;
      }).join("");
    }

    function renderLegend(rows) {
      const legend = document.getElementById("legend");
      const presentTeams = ALL_TEAMS.filter((team) => rows.some((row) => row.team === team));
      legend.innerHTML = presentTeams.map((team) => `
        <span class="legend-item">
          <span class="swatch" style="background:${TEAM_COLORS[team] || "#6b7280"};"></span>
          <span>${team}</span>
        </span>
      `).join("");
    }

    function renderChart(rows) {
      const width = 1200;
      const height = 640;
      const margin = { top: 30, right: 70, bottom: 84, left: 92 };
      const plotWidth = width - margin.left - margin.right;
      const plotHeight = height - margin.top - margin.bottom;
      const referenceRows = rows.length ? rows : roleRows();
      const nextChartState = {
        axis: {
          x: buildAxis(referenceRows.map((row) => Number(row[state.xMetric]))),
          y: buildAxis(referenceRows.map((row) => Number(row[state.yMetric])))
        },
        pointMap: new Map(),
        empty: rows.length === 0,
        title: `${state.role} ${metricMeta(state.xMetric).label} vs ${metricMeta(state.yMetric).label}`,
        subtitle: rows.length
          ? `${rows.length} players across ${state.teams.size} selected teams. Axis bounds snap to clean integers.`
          : `No teams are selected. The chart frame stays visible and uses the full ${state.role} data range.`
      };

      rows.forEach((row) => {
        nextChartState.pointMap.set(`${row.team}::${row.player}`, {
          row,
          x: scale(Number(row[state.xMetric]), nextChartState.axis.x.min, nextChartState.axis.x.max, margin.left, margin.left + plotWidth),
          y: scale(Number(row[state.yMetric]), nextChartState.axis.y.min, nextChartState.axis.y.max, margin.top + plotHeight, margin.top)
        });
      });

      if (!previousChartState) {
        previousChartState = { axis: nextChartState.axis, pointMap: new Map(), empty: true };
      }

      animationVersion += 1;
      const currentAnimationVersion = animationVersion;

      if (animationFrameId) {
        cancelAnimationFrame(animationFrameId);
      }

      const svg = document.getElementById("chart");
      const xMeta = metricMeta(state.xMetric);
      const yMeta = metricMeta(state.yMetric);
      const startChartState = previousChartState;
      const allKeys = new Set([...startChartState.pointMap.keys(), ...nextChartState.pointMap.keys()]);
      const startedAt = performance.now();
      const duration = 320;

      function drawFrame(frameAxis, framePoints, empty) {
        const grid = [];
        frameAxis.x.ticks.forEach((tick) => {
          const x = scale(tick, frameAxis.x.min, frameAxis.x.max, margin.left, margin.left + plotWidth);
          grid.push(`<line x1="${x}" y1="${margin.top}" x2="${x}" y2="${margin.top + plotHeight}" stroke="#dbe3ec" />`);
          grid.push(`<text x="${x}" y="${height - 28}" text-anchor="middle" font-family="Arial" font-size="13" font-weight="700" fill="#526176">${formatTick(tick)}</text>`);
        });
        frameAxis.y.ticks.forEach((tick) => {
          const y = scale(tick, frameAxis.y.min, frameAxis.y.max, margin.top + plotHeight, margin.top);
          grid.push(`<line x1="${margin.left}" y1="${y}" x2="${margin.left + plotWidth}" y2="${y}" stroke="#dbe3ec" />`);
          grid.push(`<text x="${margin.left - 16}" y="${y + 5}" text-anchor="end" font-family="Arial" font-size="13" font-weight="700" fill="#526176">${formatTick(tick)}</text>`);
        });

        const pointsMarkup = framePoints.map((point) => {
          const color = TEAM_COLORS[point.row.team] || "#6b7280";
          const tooltip = `${point.row.team} | ${point.row.player} | ${xMeta.label} ${Number(point.row[state.xMetric]).toFixed(2)} | ${yMeta.label} ${Number(point.row[state.yMetric]).toFixed(2)}`;
          return `
            <g opacity="${point.opacity.toFixed(3)}">
              <circle cx="${point.x.toFixed(2)}" cy="${point.y.toFixed(2)}" r="8" fill="${color}" fill-opacity="0.9" stroke="#ffffff" stroke-width="2">
                <title>${esc(tooltip)}</title>
              </circle>
              <text x="${(point.x + 11).toFixed(2)}" y="${(point.y - 11).toFixed(2)}" font-family="Arial" font-size="12" fill="#1f2937">${esc(point.row.player)}</text>
            </g>
          `;
        }).join("");

        const emptyLabel = empty
          ? `<text x="${margin.left + plotWidth / 2}" y="${margin.top + plotHeight / 2}" text-anchor="middle" font-family="Arial" font-size="22" font-weight="700" fill="#94a3b8">No team selected</text>`
          : "";

        svg.innerHTML = `
          <rect width="${width}" height="${height}" fill="#f8fbff"></rect>
          <rect x="${margin.left}" y="${margin.top}" width="${plotWidth}" height="${plotHeight}" fill="#ffffff" stroke="#d6dce6"></rect>
          ${grid.join("")}
          <text x="${margin.left + plotWidth / 2}" y="${height - 8}" text-anchor="middle" font-family="Arial" font-size="18" font-weight="700" fill="#1f2937">${xMeta.title}</text>
          <text x="28" y="${margin.top + plotHeight / 2}" text-anchor="middle" transform="rotate(-90 28 ${margin.top + plotHeight / 2})" font-family="Arial" font-size="18" font-weight="700" fill="#1f2937">${yMeta.title}</text>
          ${pointsMarkup}
          ${emptyLabel}
        `;
      }

      function step(now) {
        if (currentAnimationVersion !== animationVersion) {
          return;
        }

        const t = Math.min(1, (now - startedAt) / duration);
        const eased = 1 - Math.pow(1 - t, 3);
        const frameAxis = {
          x: {
            min: startChartState.axis.x.min + ((nextChartState.axis.x.min - startChartState.axis.x.min) * eased),
            max: startChartState.axis.x.max + ((nextChartState.axis.x.max - startChartState.axis.x.max) * eased),
            ticks: t < 0.5 ? startChartState.axis.x.ticks : nextChartState.axis.x.ticks
          },
          y: {
            min: startChartState.axis.y.min + ((nextChartState.axis.y.min - startChartState.axis.y.min) * eased),
            max: startChartState.axis.y.max + ((nextChartState.axis.y.max - startChartState.axis.y.max) * eased),
            ticks: t < 0.5 ? startChartState.axis.y.ticks : nextChartState.axis.y.ticks
          }
        };

        const framePoints = [];
        allKeys.forEach((key) => {
          const fromPoint = startChartState.pointMap.get(key);
          const toPoint = nextChartState.pointMap.get(key);
          if (!fromPoint && !toPoint) return;
          const source = fromPoint || toPoint;
          const startX = fromPoint ? fromPoint.x : toPoint.x;
          const startY = fromPoint ? fromPoint.y : toPoint.y;
          const endX = toPoint ? toPoint.x : fromPoint.x;
          const endY = toPoint ? toPoint.y : fromPoint.y;
          const startOpacity = fromPoint ? 1 : 0;
          const endOpacity = toPoint ? 1 : 0;
          framePoints.push({
            row: source.row,
            x: startX + ((endX - startX) * eased),
            y: startY + ((endY - startY) * eased),
            opacity: startOpacity + ((endOpacity - startOpacity) * eased)
          });
        });

        drawFrame(frameAxis, framePoints, nextChartState.empty);
        if (t < 1) {
          animationFrameId = requestAnimationFrame(step);
        } else {
          previousChartState = nextChartState;
          animationFrameId = null;
        }
      }

      document.getElementById("pageTitle").textContent = `OWCS Korea 2026 ${state.role}`;
      document.getElementById("chartTitle").textContent = nextChartState.title;
      document.getElementById("chartSubtitle").textContent = nextChartState.subtitle;
      document.getElementById("emptyNote").textContent = nextChartState.empty ? "Clear 상태에서도 그래프 위치는 유지됩니다." : "";
      animationFrameId = requestAnimationFrame(step);
    }

    function render() {
      renderRoleButtons();
      renderMetricButtons("xMetricButtons", state.xMetric);
      renderMetricButtons("yMetricButtons", state.yMetric);
      renderTeamButtons();
      const rows = filteredRows().sort((a, b) => a.team !== b.team ? a.team.localeCompare(b.team) : a.player.localeCompare(b.player));
      renderChart(rows);
      renderLegend(rows);
    }

    document.getElementById("roleButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-role]");
      if (!button) return;
      const nextRole = button.dataset.role;
      if (nextRole === state.role) return;
      state.role = nextRole;
      state.xMetric = DEFAULT_METRIC_PAIR[nextRole].x;
      state.yMetric = DEFAULT_METRIC_PAIR[nextRole].y;
      render();
    });

    document.getElementById("xMetricButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-key]");
      if (!button) return;
      const key = button.dataset.key;
      if (key === state.yMetric) return;
      state.xMetric = key;
      render();
    });

    document.getElementById("yMetricButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-key]");
      if (!button) return;
      const key = button.dataset.key;
      if (key === state.xMetric) return;
      state.yMetric = key;
      render();
    });

    document.getElementById("teamButtons").addEventListener("click", (event) => {
      const button = event.target.closest("button[data-team]");
      if (!button) return;
      const { team } = button.dataset;
      if (state.teams.has(team)) {
        state.teams.delete(team);
      } else {
        state.teams.add(team);
      }
      render();
    });

    document.getElementById("showAllTeams").addEventListener("click", () => {
      state.teams = new Set(ALL_TEAMS);
      render();
    });

    document.getElementById("clearTeams").addEventListener("click", () => {
      state.teams = new Set();
      render();
    });

    render();
  