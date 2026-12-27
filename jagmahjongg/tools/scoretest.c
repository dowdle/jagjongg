/* Checks of scores.c on the PC:  gcc -O2 -Wall -Wextra -I. tools/scoretest.c scores.c layouts.c -o build/scoretest */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "game.h"
#include "scores.h"
#define CHECK(c) do { if (!(c)) { printf("FAILED line %d: %s\n", __LINE__, #c); exit(1); } } while (0)
static uint32_t chip[64];
uint32_t chip_get(uint32_t w) { CHECK(w < 64); return chip[w]; }
void chip_put(uint32_t w, uint32_t v) { CHECK(w >= 3 && w < 64 && v < 65536); chip[w] = v; }

int main(void)
{
    int run, i, l;
    CHECK(layouts[0].count == 144 && score_of(0, 754, 0) == 2880 + 446 && score_of(0, 754, 16) == 2880 + 446 - 320);
    CHECK(score_of(0, 1200, 0) == 2880 && score_of(0, 9999, 0) == 2880);
    for (run = 0; run < 400; run++) {
        static int first[128];
        int boards = 1 + rand() % layout_count, games = rand() % 400;
        for (i = 0; i < 64; i++) chip[i] = run & 1 ? (uint32_t)rand() & 0xFFFF : 0xFFFF;    /* foreign or new chip */
        chip[63] = 0xFFFF;
        load_scores();
        for (l = 0; l < layout_count; l++) { CHECK(worst(l) < 0); first[l] = -1; }
        for (i = 0; i < games; i++) {
            uint32_t s = 20 + (uint32_t)rand() % (rand() % 4 ? 900 : 6000), c = rand() % 2 ? 0 : (uint32_t)rand() % 80, keep[64];
            int k, n, n0, rank, at, better = 0, v, writes = 0;
            uint8_t p[PER_BOARD];
            struct high_score copy[PLACES];
            l = rand() % boards;
            v = score_of(l, s, c);
            n0 = sorted(l, p);
            for (k = 0; k < n0; k++) better += score_of(l, best[p[k]].time, best[p[k]].cheats) > v;
            memcpy(keep, chip, sizeof chip);
            rank = rank_of(l, s, c);
            CHECK(!memcmp(keep, chip, sizeof chip));
            at = add_score(l, s, c);
            for (k = 0; k < 64; k++) writes += keep[k] != chip[k];
            CHECK(writes <= 3 && (at >= 0) == (rank > 0));
            n = sorted(l, p);
            CHECK(n <= PER_BOARD);
            for (k = 1; k < n; k++)
                CHECK(score_of(l, best[p[k - 1]].time, best[p[k - 1]].cheats) >= score_of(l, best[p[k]].time, best[p[k]].cheats));
            if (rank) {
                CHECK(rank > better && score_of(l, best[at].time, best[at].cheats) == v);
                CHECK(score_of(l, best[p[rank - 1]].time, best[p[rank - 1]].cheats) == v);
                if (v > first[l]) first[l] = v;
            } else if (n0 < PER_BOARD) for (k = 0; k < PLACES; k++) CHECK(best[k].layout != FREE);
            if (boards <= PLACES) for (k = 0; k < boards; k++)         /* the best of each board is never lost */
                CHECK(first[k] < 0 || (sorted(k, p) > 0 && score_of(k, best[p[0]].time, best[p[0]].cheats) == first[k]));
            memcpy(copy, best, sizeof best); memcpy(keep, chip, sizeof chip);
            load_scores();                                             /* power off and on */
            for (k = 0; k < PLACES; k++)
                CHECK(copy[k].layout == best[k].layout && (best[k].layout == FREE || (copy[k].time == best[k].time && copy[k].cheats == best[k].cheats)));
            CHECK(!memcmp(keep, chip, sizeof chip));
        }
    }
    printf("high scores: points, ranks, limits and the chip right in 400 random histories\n");
    return 0;
}
