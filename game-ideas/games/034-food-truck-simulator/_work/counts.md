# Counts behind 08 and 09 (made anew on 2026-12-26)

**Method.** All 1,353 collected reviews (`_work/reviews/raw.jsonl`: 425 negative, 928 positive, 26 languages) were read again in full, one by one, and each was given codes for every point of 08 and 09. Afterwards every code was tested with a word search in all languages, and each hit without the code was read once more. The codes are in `_work/tmp/r2/codes-neg.tsv` and `codes-pos.tsv`, their meaning in `scheme.md` there.

- A figure counts clear cases only. Doubtful ones stand apart and are in no figure.
- One review can count for several points.
- **Basis:** x of 425 negative, y of 928 positive. The first count used only the 1,207 reviews with a number (408 and 799). The other 146 hold a word or a sign; they have no number in raw.jsonl and are called NS1 to NS17 (negative) and PS1 to PS129 (positive) here, in the order of that file; in the lists below "N 46 S1 50" means N46, NS1, N50. Those that count for a point: NS1 (speed), NS2 (no Chinese), NS3 (same again), NS6 and NS14 (laborious), NS8 (faults), NS10 (left alone), NS17 (rush), PS36 (calm), PS118 and PS124 (hungry); 91 of the positive ones only say good, fun or the like. `gm reviews 034 N23 P104` prints a numbered one.
- **To test a figure:** from the project folder, `python3 -I games/034-food-truck-simulator/_work/tmp/r2/points.py` prints every count, `.../r2/sh.py N12 PS36` a review with its codes, `.../r2/cites.py 09` every sentence of a file that cites a review beside the passage it rests on.
- **Doubles:** every review counts as one, as before. Only one pair is the same word for word: N204 and P739. Partly the same: P557 holds nearly all of P178, P188 two paragraphs of P76, P351 much of P243 and P116, P361 some of P243, P421 the first half of P412, P751 some of P665; P694 rewords P682; P402 is put together from press reviews.

## 09, what players disliked

**1 Sushi** (first count: about 80 negative, about 60 positive) Clear = the cutting, rolling or number game is named, or sushi is blamed.
- negative, 74: N 6 28 33 35 38 44 50 56 58 62 65 77 79 83 84 87 91 99 103 104 105 106 107 111 113 124 125 129 130 137 173 178 179 185 200 210 213 220 232 239 245 246 255 256 260 264 268 270 272 274 276 278 281 287 295 297 301 315 319 320 323 327 330 331 349 352 355 358 362 367 386 394 395 399
- positive, 52: P 154 172 174 176 180 182 199 227 228 239 251 276 293 298 299 304 306 312 324 333 334 337 338 341 344 348 360 393 401 451 453 476 486 490 492 496 503 544 570 608 619 629 683 691 703 728 730 735 747 793 795 798
- doubtful, not counted: N 47 139 164 192 201 277 279 289 326 375, P 52 320 331 477 545

**1a of these: the small game itself is named**
- negative, 63: N 6 28 33 35 38 44 50 56 58 62 77 79 83 84 87 91 99 103 104 105 106 107 113 124 125 129 130 137 173 178 179 185 200 210 213 220 232 245 246 255 256 260 264 268 270 272 276 278 281 287 295 297 315 319 327 330 349 352 358 362 386 394 399
- positive, 39: P 154 172 174 176 180 182 199 227 239 251 293 298 299 304 306 324 334 337 338 341 348 360 393 401 451 453 476 486 496 503 544 608 619 629 683 691 703 747 793
- doubtful, not counted: N 47 139 164 192 201 277 289 326 375, P 477 545

**1b of these: only the keys are the trouble (number block, French or other keyboard, right key not taken)** (first count: ten negative)
- negative, 14: N 33 83 91 104 113 125 178 179 185 255 278 281 297 319
- positive, 9: P 172 174 227 298 334 338 393 486 608
- doubtful, not counted: N 107 330 399

**2 Slow and jerky picture** (first count: about 80 and about 90) Also heat and long loading.
- negative, 93: N 1 4 6 7 8 11 14 16 18 21 23 24 26 27 28 31 32 36 37 38 43 45 46 S1 50 51 60 62 63 65 67 69 71 74 78 82 87 92 93 96 97 98 101 102 108 109 110 113 120 128 129 131 135 137 138 141 142 144 154 158 161 168 170 173 180 182 193 196 206 209 216 217 220 228 229 230 245 252 254 279 296 307 310 316 328 341 345 357 358 371 379 395 404
- positive, 106: P 1 2 7 10 15 16 22 29 33 35 37 42 45 49 50 51 54 56 58 61 63 70 75 77 80 86 89 91 92 103 105 110 116 117 123 131 137 141 143 146 153 158 159 163 164 171 179 196 201 203 205 207 211 212 214 218 219 229 231 233 237 259 262 264 268 276 279 280 284 296 298 304 308 329 331 347 349 350 353 361 363 364 371 382 387 396 404 430 432 435 439 450 528 530 608 616 660 671 680 713 728 733 740 751 766 774
- doubtful, not counted: N 25 284, P 14 40 68 99 102 127 511 793

**3 Faults, all kinds** (first count: about 85 to 90 negative)
- negative, 154: N 2 5 16 20 21 24 30 32 37 38 39 44 45 47 48 53 54 55 56 60 62 65 68 70 75 76 78 83 86 87 91 92 93 99 102 103 104 105 108 109 110 114 121 123 124 125 126 127 129 130 131 132 135 140 143 144 146 152 156 157 159 162 165 166 168 169 170 172 173 174 175 177 179 180 182 185 186 188 189 190 191 192 194 198 199 200 202 205 207 209 214 215 216 218 223 224 226 227 231 234 235 236 240 241 243 248 252 254 258 260 261 262 263 266 S8 277 278 279 289 292 293 296 297 302 303 305 308 311 321 332 338 339 340 345 349 350 351 355 356 371 374 376 378 380 381 384 385 387 388 389 393 400 402 404
- positive, 110: P 3 12 15 26 37 56 58 75 77 84 98 108 112 131 136 141 146 160 169 170 171 173 179 219 220 224 228 247 255 259 262 267 268 269 272 276 277 288 292 296 299 304 308 309 315 316 318 321 337 338 339 348 356 360 361 362 372 383 386 389 391 395 396 397 401 431 436 438 449 450 461 474 477 478 486 495 499 500 503 529 530 567 602 608 612 625 643 650 655 660 669 680 683 685 687 691 699 704 727 740 741 751 763 766 776 777 782 783 785 798
- doubtful, not counted: N 117 325, P 29 130 138 293 613 663 667 732

**3a of these: something stops the game (quest or thing blocked for good, save lost, crash, freeze)**
- negative, 76: N 2 5 21 24 30 32 38 39 44 47 54 55 65 75 76 78 83 86 93 99 102 103 104 108 123 124 125 130 135 146 156 165 166 168 172 174 175 177 186 188 189 190 191 192 194 200 202 205 215 223 224 226 227 231 235 248 260 261 263 278 279 297 302 305 311 332 338 339 349 350 351 355 376 381 388 404
- positive, 34: P 3 56 77 108 141 146 179 224 262 267 269 272 277 288 316 372 383 386 389 391 395 431 436 438 478 486 503 530 602 643 660 683 727 777
- doubtful, not counted: N 105 162 236 240, P 98 138 293 495

**3b of these: crash or freeze**
- negative, 24: N 21 30 54 55 102 108 165 175 190 191 194 200 223 226 227 231 279 305 311 338 339 351 381 388
- positive, 13: P 3 56 77 141 146 262 269 272 288 389 436 438 530

**4 Short, or the same again** (first count: 45 and about 55)
- negative, 64: N 3 4 20 28 33 42 45 55 65 88 90 98 100 111 116 120 122 S3 140 149 153 154 159 169 171 181 183 184 203 207 208 210 211 213 219 220 221 239 241 242 245 246 260 266 271 282 288 293 310 312 321 324 343 344 345 348 356 362 374 377 386 395 402 407
- positive, 68: P 14 41 103 105 116 154 173 268 295 298 301 333 337 342 351 376 410 412 421 439 443 459 460 468 476 481 489 500 510 520 527 541 579 584 601 608 609 612 616 618 624 627 633 641 646 651 660 665 668 672 685 687 689 693 709 716 718 740 744 748 749 750 751 756 763 783 785 787
- doubtful, not counted: N 21 34 127 133 228 291 329, P 192 212 286 304 356 405 418 507 524 596 613 686 765

**4a of these: the same again, boring after a while**
- negative, 38: N 3 4 20 33 55 90 111 116 120 122 S3 140 153 154 159 169 183 184 203 207 211 219 221 241 271 288 293 312 321 324 343 344 345 362 374 377 395 407
- positive, 34: P 41 103 298 301 333 337 412 421 439 443 459 468 476 500 510 520 609 616 627 633 651 660 665 668 687 689 718 740 744 751 756 763 785 787
- doubtful, not counted: N 21 100 133 228 291 329, P 192 356 418 524

**4b of these: too short, too little in it, nothing after the story**
- negative, 37: N 28 42 45 65 88 98 100 120 149 153 171 181 184 208 210 213 220 221 239 241 242 245 246 260 266 282 310 321 324 344 348 356 362 386 395 402 407
- positive, 50: P 14 105 116 154 173 268 295 298 301 333 337 342 351 376 410 412 421 443 459 460 481 489 527 541 579 584 601 608 609 612 616 618 624 627 641 646 651 668 672 685 689 693 709 716 740 748 749 750 751 783
- doubtful, not counted: N 34 127, P 212 286 304 405 500 507 596 613 686 765

**5 Left alone by the studio** (first count: 30 negative)
- negative, 37: N 70 198 213 235 239 251 254 258 260 277 280 285 287 296 303 S10 319 343 345 348 351 358 364 369 374 376 377 378 381 383 384 385 386 387 390 393 404
- positive, 13: P 616 660 680 690 691 716 728 740 743 751 766 774 779
- doubtful, not counted: N 53 150 180 182 234 236 286 299 311, P 241 544 609 624 625 704 713

**6 Driving** (first count: 38 and 32)
- negative, 37: N 10 12 28 32 33 37 51 54 58 60 68 87 97 98 106 119 120 122 136 147 178 182 184 201 203 210 212 260 261 287 291 311 319 348 349 360 393
- positive, 47: P 12 56 57 77 87 136 151 153 164 167 174 178 197 242 259 283 307 318 322 336 339 401 402 404 407 423 439 477 531 544 553 557 566 567 587 601 616 636 665 669 670 711 713 744 751 782 793
- doubtful, not counted: N 183 185 362, P 105 155 251 466 549

**7 Cutting, sushi not counted** (first count: 34 negative) Of these: the result ignores the cut, 30: N 33 38 39 41 61 90 108 112 129 164 173 225 335, P 76 116 158 164 178 188 200 209 243 304 329 337 339 351 361 545 557; the cutting itself fails, 28: N 10 32 63 86 93 101 108 110 112 123 138 143 151 168 174 332, P 110 154 255 263 283 289 299 331 339 348 362 545; only tedious, hard or bad, 19: N 6 12 19 42 51 60 78 87 160 300 331 339, P 12 56 105 123 300 336 453.
- negative, 39: N 6 10 12 19 32 33 38 39 41 42 51 60 61 63 78 86 87 90 93 101 108 110 112 123 129 138 143 151 160 164 168 173 174 225 300 331 332 335 339
- positive, 34: P 12 56 76 105 110 116 123 154 158 164 178 188 200 209 243 255 263 283 289 299 300 304 329 331 336 337 339 348 351 361 362 453 545 557
- doubtful, not counted: P 567 691

**8 Led by the hand too long** (first count: 23 negative)
- negative, 32: N 6 12 26 34 35 52 53 54 72 73 85 87 88 98 117 164 173 176 181 185 216 239 291 298 312 323 335 336 343 348 368 398
- positive, 19: P 14 71 77 84 100 117 123 144 146 164 226 255 349 453 585 609 614 691 780
- doubtful, not counted: N 116 135 222 288, P 12 154 241

**9 One thing at a time in the hand** (first count: 23 and about 27)
- negative, 24: N 6 10 17 33 58 59 62 76 90 132 137 139 159 160 201 246 249 279 300 331 335 339 397 406
- positive, 21: P 76 116 159 160 178 188 228 243 268 279 329 348 351 396 397 515 557 573 587 625 691
- doubtful, not counted: N 391

**10 Storage, shopping, throwing away** (first count: 30 and about 20) Of these, things can't be sorted or moved, 39: N 32 52 56 58 67 87 91 111 120 131 132 154 164 167 178 179 184 246, P 12 24 75 113 133 146 153 168 170 174 180 211 239 241 276 303 306 311 312 360 569.
- negative, 37: N 6 12 28 32 35 44 52 56 58 62 67 68 78 87 91 106 111 120 131 132 154 164 167 173 178 179 181 184 185 203 246 267 289 295 331 345 348
- positive, 52: P 12 24 37 75 76 87 105 113 133 146 153 154 168 170 174 180 181 209 211 215 218 226 233 239 241 255 259 268 276 277 279 283 303 304 306 311 312 322 327 336 348 350 360 403 485 531 545 569 603 627 691 760
- doubtful, not counted: N 182 359, P 461

**11 Rush and stress** (first count: 21 negative) Of these, too little time for the orders, 21: N 12 17 25 28 37 41 67 68 90 94 139 160 267 278, P 96 148 154 232 339 448 615.
- negative, 23: N 12 17 25 28 29 37 41 52 61 67 68 90 94 112 139 160 164 167 184 267 278 301 S17
- positive, 11: P 96 148 154 170 232 276 339 448 453 615 785
- doubtful, not counted: N 10 35 57 81 140 151 179 394 399, P 76 105 134 188 417 521 560 662 706 742

**12 Keys and gamepad** (first count: 38 negative, which took in clumsy handling) Keys that can't be changed or fail, keyboard layout, number block, left hand, gamepad.
- negative, 31: N 10 22 26 29 33 44 83 91 95 104 113 125 150 160 178 179 185 189 222 227 229 244 251 255 278 281 297 311 313 319 332
- positive, 16: P 167 172 174 201 227 298 334 338 393 486 495 498 544 608 625 750
- doubtful, not counted: N 107 330

**12x Clumsy handling in general (picking up, aiming, putting down), not in the figure of point 12**
- negative, 32: N 3 10 12 32 33 41 45 57 101 140 151 160 174 176 195 201 237 257 278 284 287 289 301 318 323 335 363 376 391 395 402 403
- positive, 21: P 110 158 159 283 304 306 328 329 338 348 402 453 458 511 529 613 667 687 740 751 763
- doubtful, not counted: N 269 273 340 341 372, P 12 151 178 213 339 682 694

**13 No saving when wanted** (first count: 18 negative)
- negative, 20: N 6 33 55 64 65 76 102 110 120 121 126 134 141 163 167 168 178 200 321 322
- positive, 20: P 16 53 75 80 126 131 148 154 174 212 224 238 277 283 304 307 326 348 381 389
- doubtful, not counted: N 159

**14 No time to prepare** (first count: 15 negative)
- negative, 21: N 12 17 19 25 28 32 41 42 44 58 59 67 78 98 106 139 168 225 287 293 299
- positive, 23: P 67 102 105 123 124 125 133 148 151 154 158 170 241 283 335 336 350 404 453 567 657 674 793
- doubtful, not counted: N 94

**15 Food rots too fast** (first count: 17 negative) Of these, by the word too fast, 22: N 6 12 63 76 106 143 178 266 278, P 49 174 180 181 211 215 228 233 268 277 627 691 798.
- negative, 18: N 6 12 33 63 76 78 87 106 120 124 143 178 210 260 266 278 295 348
- positive, 15: P 49 105 174 180 181 211 215 228 233 255 268 277 627 691 798
- doubtful, not counted: N 58 68 259

**16 Language missing or broken** (first count: 15 negative)
- negative, 16: N 5 9 15 27 33 37 43 57 63 65 69 111 S2 204 218 311
- positive, 34: P 7 13 20 26 35 42 44 47 58 59 61 65 72 76 77 86 87 105 116 126 134 179 197 213 217 243 351 361 503 530 594 700 739 784
- doubtful, not counted: N 279, P 57 232 S103

**17 Noise** (first count: 13 negative)
- negative, 15: N 1 3 11 32 33 36 68 87 138 159 170 266 290 382 393
- positive, 7: P 18 20 45 84 215 233 348
- doubtful, not counted: N 336, P 92 146

**18 Achievements that don't come** (first count: 9 and 4)
- negative, 10: N 210 213 258 278 293 321 344 345 356 402
- positive, 6: P 548 658 691 763 788 798

**19 Sushi in Chinatown** (first count: 9 and 1)
- negative, 9: N 84 129 145 201 204 246 286 342 348
- positive, 1: P 739
- doubtful, not counted: N 347

**20 Upgrades without effect, money without use** (first count: 13 and 8)
- negative, 12: N 42 50 65 90 111 112 159 181 221 279 344 395
- positive, 8: P 94 105 114 117 528 608 609 627
- doubtful, not counted: N 28 266, P 164 500

**21 One wrong click costs the dish** (first count: 2 and 2)
- negative, 4: N 13 19 197 314
- positive, 2: P 348 796
- doubtful, not counted: N 310

**22 Guests who stand and don't order** (first count: 5 and 2)
- negative, 7: N 220 242 296 366 377 380 407
- positive, 2: P 461 798

**23 Unfinished, released too early (new)** Not in this figure: has or had potential, said in so many words by 50: N 12 41 58 65 78 91 97 114 131 138 160 183 219 264 284 324 345 359 372 377 382 390 395, P 35 48 56 87 110 123 131 142 146 158 159 164 226 251 298 303 341 348 405 492 665 685 691 716 740 751 779.
- negative, 40: N 3 27 37 40 41 51 53 54 62 63 65 87 89 92 94 98 100 109 122 135 163 179 189 213 214 217 226 229 235 241 254 260 277 291 340 341 348 371 372 376
- positive, 11: P 146 158 160 251 283 296 297 304 543 624 665
- doubtful, not counted: N 7 68 287, P 342 551

**24 Looks (new)** Dated, ugly, blurred, bad models. Of these, the food, 15: N 35 42 50 65 100 260 266 395, P 12 158 218 227 485 691 710.
- negative, 21: N 3 4 23 28 33 35 36 42 50 65 100 148 157 242 260 266 310 318 336 395 404
- positive, 25: P 1 4 12 18 45 58 65 90 96 105 110 119 158 218 227 361 372 382 485 616 691 710 733 766 798
- doubtful, not counted: N 128, P 9 243 329 429 613

**25 Story, figures, voices (new)** Of these, the story itself is thin, worn, boring or badly made, 15: N 28 111 185 242 266 288 291 334 344 348, P 154 197 349 780 798.
- negative, 20: N 6 10 28 61 111 129 147 185 242 256 266 288 291 293 304 334 335 344 348 386
- positive, 12: P 18 77 105 154 197 304 349 402 666 691 780 798
- doubtful, not counted: N 80 98 187, P 200 329 677

**26 No say in the menu (new)** Menu can't be chosen, an order can't be refused, guests order what is not wanted.
- negative, 9: N 32 85 117 173 181 319 346 350 359
- positive, 15: P 37 154 164 226 241 283 336 404 523 567 579 603 665 691 799

### Smaller complaints and side counts (09, Part C)

**Price too high, or a sale advised**
- negative, 27: N 63 88 109 125 141 144 148 155 175 182 213 221 227 234 239 241 242 245 306 310 321 331 337 339 356 377 404
- positive, 24: P 153 210 271 318 333 337 459 486 527 577 587 616 618 641 642 660 677 743 748 751 756 766 793 798
- doubtful, not counted: N 129 163, P 413 593 603 685 732 776

**of these: advises to wait for a sale**
- negative, 5: N 88 144 213 242 331
- positive, 18: P 153 210 271 318 486 527 577 587 616 618 642 660 677 748 751 756 766 798
- doubtful, not counted: P 413 685 732 776

**Too little freedom (fixed places, can't leave the truck, kitchen can't be arranged)**
- negative, 7: N 133 153 185 307 312 365 406
- positive, 14: P 77 96 105 178 197 212 279 347 361 523 557 573 685 793

**Day, opening hours or shift too short**
- negative, 7: N 17 28 167 173 178 183 267
- positive, 12: P 32 174 215 228 239 255 277 348 407 412 485 534
- doubtful, not counted: P 404

**Laborious, too many small steps, like a second job**
- negative, 13: N 37 57 100 195 201 253 S6 266 329 S14 353 367 400
- positive, 5: P 402 550 566 718 798
- doubtful, not counted: N 396, P 767

**Side jobs or other small games disliked**
- negative, 10: N 61 87 139 201 309 326 352 358 375 395
- positive, 8: P 12 116 136 164 251 480 609 721
- doubtful, not counted: P 76

**Too little explained**
- negative, 8: N 233 238 241 246 283 310 318 404
- positive, 6: P 77 347 356 495 497 691
- doubtful, not counted: N 405, P 525 770

**Motion sickness, headache, sore eyes**
- negative, 8: N 3 23 94 109 138 158 300 395
- positive, 5: P 1 18 45 211 671
- doubtful, not counted: P 344 382

**No consequences, too easy**
- negative, 6: N 10 50 153 291 404 407
- positive, 4: P 239 329 729 748
- doubtful, not counted: P 480

**Halloween decoration stays on**
- negative, 1: N 225
- positive, 2: P 444 452

**Says that the game was given back (Steam itself marks 53)**
- negative, 48: N 3 9 10 11 17 19 22 24 36 41 45 51 54 85 87 92 96 102 118 161 170 180 195 196 197 216 222 226 229 233 234 269 271 290 306 311 312 314 318 335 338 346 350 351 357 360 369 388
- positive, 8: P 1 63 96 209 602 671 699 737
- doubtful, not counted: P 530

### Wishes (both sides together)

**More dishes** (first count: about 22)
- negative, 2: N 120 278
- positive, 34: P 61 104 159 243 268 286 301 303 312 333 341 351 460 464 472 489 530 534 544 558 596 609 618 627 685 689 691 716 740 749 753 756 779 783

**Drinks** (first count: 15)
- negative, 4: N 100 221 278 362
- positive, 13: P 159 243 298 320 333 351 392 403 466 544 575 627 716

**Two or more players** (first count: 12)
- negative, 1: N 164
- positive, 13: P 245 366 409 457 553 575 649 701 726 742 754 764 792

**Route line or marks on the map** (first count: 10)
- negative, 10: N 32 33 58 120 167 178 181 212 220 266
- positive, 6: P 24 174 381 575 587 598

**Staff or machines that help** (first count: 7)
- negative, 5: N 61 111 112 345 395
- positive, 6: P 38 563 567 711 718 742

**Own recipes**
- negative, 1: N 314
- positive, 7: P 159 279 312 361 404 523 625

**Bigger or special trucks**
- negative, 2: N 85 221
- positive, 5: P 396 404 472 527 749

**Horn**
- negative: none
- positive, 4: P 243 351 625 691

**Difficulty or time as a setting**
- negative, 2: N 106 295
- positive, 7: P 162 215 324 348 404 417 569

## 08, what players liked

**1 The cooking, the serving or the loop itself is praised** (first count: about 270 for cooking, fun and calm together)
- negative, 14: N 3 6 28 35 87 98 106 111 131 136 204 260 278 295
- positive, 106: P 12 17 35 37 41 48 49 58 61 76 77 85 90 103 106 115 132 137 154 158 159 164 169 174 188 193 200 203 207 208 217 219 223 227 242 246 253 260 265 266 282 286 299 304 312 314 318 327 348 353 354 370 377 402 404 434 439 450 451 455 466 469 473 478 486 492 494 503 507 523 530 536 542 545 558 567 598 599 601 607 612 628 629 630 633 636 648 651 653 654 687 691 700 713 739 740 743 744 752 756 779 782 785 787 793 798
- doubtful, not counted: N 33 395, P 319 479 650

**2 Relaxing, by a direct word** (first count: 25)
- negative, 3: N 106 135 344
- positive, 29: P 40 51 102 124 208 250 261 262 299 357 S36 494 500 509 516 519 555 557 558 559 569 586 687 689 723 724 740 773 779
- doubtful, not counted: N 264, P 71 193 381 453 461 520 599 622

**2x Less calm than hoped** (first count: 4)
- negative, 4: N 140 201 267 346
- positive, 5: P 24 137 154 276 662

**3 Story, figures, voices** (first count: about 66)
- negative, 4: N 87 91 264 321
- positive, 61: P 7 19 21 28 36 44 45 51 75 84 87 140 152 154 158 159 217 241 255 265 266 270 312 314 377 389 396 402 410 434 435 450 461 467 530 533 539 551 576 586 605 607 616 654 665 667 681 682 685 694 697 700 705 722 727 740 761 772 779 782 785
- doubtful, not counted: N 331, P 33 35 79 226 250 274 356 375 427 478 480 487 554 765 787

**4 Challenge, pressure** (first count: about 40)
- negative, 3: N 173 264 362
- positive, 43: P 12 17 48 49 51 68 124 137 153 162 166 174 189 244 259 294 347 348 352 353 354 360 365 377 439 455 467 513 530 548 553 576 578 591 599 601 651 654 658 703 704 785 793
- doubtful, not counted: N 295, P 77 117 179 316 320 332 350 526 527 560 589 592 653 700 740 770 779

**5 The team or its updates** (first count: 37)
- negative, 2: N 35 179
- positive, 54: P 16 24 43 53 56 64 70 74 75 97 103 122 123 125 139 146 149 156 160 166 169 191 213 216 219 226 232 247 264 283 287 309 337 348 350 353 356 357 369 388 403 410 441 449 456 468 508 518 530 533 548 567 608 654
- doubtful, not counted: P 117 218 255 279 311 404 406 509

**5a of these: the updates made the game clearly better** (first count: 20)
- negative, 2: N 35 179
- positive, 29: P 43 53 56 64 75 123 139 156 160 166 191 213 219 232 264 283 287 309 357 388 403 449 456 468 518 530 548 567 608
- doubtful, not counted: P 406

**6 Making the truck or garage one's own** (first count: about 36)
- negative, 2: N 61 335
- positive, 38: P 35 41 52 61 75 76 102 116 125 154 158 159 164 200 212 249 262 279 304 314 334 337 347 353 354 361 377 381 441 450 454 459 607 608 687 751 779 785

**7 Side jobs, change of tasks** (first count: about 22)
- negative, 2: N 138 266
- positive, 32: P 35 42 44 46 51 58 61 71 87 140 154 164 178 197 212 347 377 381 394 397 469 470 480 533 536 557 587 607 633 637 654 743
- doubtful, not counted: P 152 262 266 486 681 766

**7x Varied in general or many dishes, no side job named**
- negative: none
- positive, 18: P 12 17 19 41 49 53 85 195 314 354 434 573 682 694 703 751 778 785

**8 Open city, finds** (first count: about 25)
- negative: none
- positive, 34: P 12 35 52 61 75 76 85 197 200 212 217 262 265 279 312 314 354 356 361 377 381 553 586 607 608 637 691 724 740 751 779 781 782 785
- doubtful, not counted: P 41 58 77 103 470 689

**9 Wild driving, flying bodies** (first count: about 21)
- negative: none
- positive, 22: P 17 68 97 137 147 150 154 209 356 360 393 399 402 447 450 470 478 479 489 567 612 654
- doubtful, not counted: P 641

**9a Driving as such** (first count: 15)
- negative, 1: N 359
- positive, 20: P 12 45 125 150 200 201 210 235 306 317 340 348 353 478 486 533 682 694 753 785

**10 Music, radio** (first count: 15)
- negative, 1: N 335
- positive, 14: P 12 150 187 193 220 249 329 404 435 516 558 632 724 740
- doubtful, not counted: P 274

**11 The sister game is named (Gas Station Simulator)** (first count: 69 and 87)
- negative, 70: N 3 23 24 28 29 30 33 37 38 42 50 65 68 75 85 88 93 94 100 106 111 118 122 129 135 136 138 139 147 148 154 176 177 180 181 189 200 201 203 218 220 226 235 238 245 256 260 277 286 288 293 312 321 331 334 336 339 340 343 348 362 365 376 377 381 382 383 390 395 408
- positive, 82: P 6 15 16 24 26 35 37 38 44 47 49 50 53 60 70 71 74 75 91 92 94 98 103 110 116 117 122 137 141 143 162 164 171 173 178 193 200 212 214 215 220 226 233 241 262 270 276 279 283 300 312 322 329 342 347 351 354 356 357 361 369 372 377 397 402 453 473 478 492 533 544 545 557 573 599 613 616 627 691 740 763 774
- doubtful, not counted: P 105

**11a of these: as a reason to like this one** (first count: about 28)
- negative, 2: N 200 321
- positive, 40: P 6 16 26 35 37 44 47 60 70 74 75 91 103 122 137 141 171 193 200 214 215 233 255 270 300 312 342 356 357 377 473 533 545 573 599 605 613 691 740 763

**11b of these: as the better game**
- negative, 45: N 3 23 29 33 37 42 65 68 75 85 88 93 94 100 111 118 122 129 136 139 148 154 176 177 181 189 201 203 218 220 238 245 260 277 288 312 321 339 340 365 376 381 382 395 408
- positive, 8: P 110 173 178 279 453 557 616 627
- doubtful, not counted: P 212

**12 Real steps, detail** (first count: about 17)
- negative, 1: N 335
- positive, 41: P 25 31 58 76 85 116 137 179 188 193 207 210 212 231 262 279 316 341 347 351 353 356 361 374 381 397 400 405 455 476 477 478 535 536 545 601 652 700 713 744 753
- doubtful, not counted: N 147, P 103 665

**12a works or worked in a kitchen**
- negative, 3: N 41 59 106
- positive, 3: P 282 374 494

**13 Own menu or free mode praised** (first count: 14)
- negative: none
- positive, 14: P 64 109 123 160 181 225 232 388 410 453 557 558 654 782
- doubtful, not counted: P 352 360 435 498 601

**13a Own menu or free mode wished for** (first count: 16) Together with point 26 of 09 (menu can't be chosen): 24 positive reviews.
- negative: none
- positive, 18: P 14 53 67 84 164 221 226 241 283 312 336 393 404 417 523 567 579 737

**14 The teaching** (first count: about 9)
- negative, 3: N 173 270 362
- positive, 17: P 17 52 125 137 243 287 294 329 337 351 467 478 525 621 665 685 707

**15 Helps with ADHD, sickness or a hard time** (first count: 5) P721 is out: the writer has trouble enjoying games and defends this one, but doesn't say that it helps.
- negative: none
- positive, 3: P 467 545 704
- doubtful, not counted: P 559

**16 Looks, places, mood (new)**
- negative, 5: N 25 135 173 222 264
- positive, 57: P 12 26 37 39 57 81 90 92 116 122 137 155 158 159 187 190 193 201 207 214 220 233 245 249 253 271 298 306 329 341 348 353 356 402 404 406 410 429 443 466 476 486 504 554 558 582 603 627 691 724 740 751 753 756 779 785 793
- doubtful, not counted: P 274 375 413

**17 Runs well, no faults met or faults repaired (new)**
- negative, 3: N 25 122 302
- positive, 39: P 12 32 47 52 71 88 94 97 121 122 127 128 140 151 168 174 180 187 239 322 325 329 333 352 353 370 403 456 468 473 524 533 558 565 586 607 705 720 760

**18 Building up, upgrades, managing (new)**
- negative, 2: N 28 372
- positive, 36: P 21 31 35 41 45 51 52 102 106 164 194 219 248 257 262 316 337 341 353 354 402 441 542 599 608 677 679 682 694 724 743 751 778 779 781 785

**19 Worth its price (new)**
- negative, 2: N 91 135
- positive, 31: P 35 36 50 75 86 136 156 158 187 213 322 327 365 369 439 451 456 469 492 500 506 519 554 561 586 587 622 682 694 705 760
- doubtful, not counted: P 375 509 530 667 695

**General praise without a named reason (good, fun, addictive, recommended)**: 668 of 928 positive reviews, 588 of them without naming the cooking; 44 of 425 negative ones also call it fun or a good idea. No list, see `l1f` in the code files. Of the 588, 190 give a reason from another point of 08, 245 have no other code at all.
