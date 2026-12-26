import sys; sys.path.insert(0, 'D:/Omar Games/games/019-aquarist/_work/tmp')
from edit import apply
G = 'D:/Omar Games/games/019-aquarist/'
apply(G+'09-what-players-disliked.md', [
('4 of 193 bad reviews (N38, N42, N43, N64) and about 10 good ones (1%) complain', '5 of 193 bad reviews (N19, N38, N42, N43, N64) and about 13 good ones (2%) complain'),
('33 of 193 bad reviews (17%); 38 good ones name the lessons, about a dozen of them with a complaint.', '27 of 193 bad reviews (14%) complain about the lessons (read by hand); 38 good ones name them, about a dozen of those with a complaint.'),
('as a complaint: 25 of 193 bad reviews (13%)', 'as a complaint: 24 of 193 bad reviews (12%, read by hand)'),
('and the lessons allow no save at all (N43, N138, P687).', 'and the lessons allow no saving by hand (N43, N138, P687).'),
('about 10 good ones wish for better fish behaviour or truer rules', 'about 15 good ones wish for better fish behaviour or truer rules'),
])
apply(G+'08-what-players-liked.md', [
('about 190 of 844 good reviews (23%), the most frequent topic, just ahead of building.', 'about 190 of 844 good reviews (23%, word hits, checked by sample); with building, the most frequent topic.'),
('about 14 good reviews (under 2%) say it outright (read by hand), often warm and personal.', 'about 23 good reviews (3%) say it outright (read by hand: P27, P46, P122, P154, P169, P203, P296, P342, P360, P390, P400, P401, P449, P455, P524, P597, P615, P630, P637, P737, P747, P758, P834), often warm and personal.'),
])
apply(G+'03-progression-and-economy.md', [
('Only the Christmas sets come back, since December 2025 also those of earlier years,', 'Only the Christmas sets come back every year, since December 2025 also those of earlier years,'),
])
apply('D:/Omar Games/checks/019-1.md', [
('3. Mended. 08-6: about 14 good reviews (under 2%), read by hand.', '3. Mended. 08-6: about 23 good reviews (3%), read by hand; their numbers are in the line.'),
('09-3 4 bad and about 10 good;', '09-3 5 bad and about 13 good;'),
('5. Mended. 03: Halloween 2022 sets were limited (offered again in 2023, so not only Christmas ever came back), Chinese New Year 2026 "limited-time" with no return found; only Christmas sets come back each year.', '5. Mended. 03 and 02: the Halloween set of 2022 was limited and offered again in 2023 (the 2024 post is only a sales bundle), the Chinese New Year 2026 items were "limited-time" with no return found; only Christmas sets come back every year.'),
])
