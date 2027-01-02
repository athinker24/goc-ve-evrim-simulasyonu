#!/bin/sh
# Denizcilik adımının zinciri, sırayla: sh son_deniz.sh (ATLAS_REPO, ATLAS_GECICI, YAYIL; kasabasız girdiler: k12, n_k12, fazk, bb_0..2 [COL=3 son_bedel.py])
B=$ATLAS_GECICI; set -e; export COL=3
python3 son_kasaba.py $B/fazk.npz $B/bb_ $B/kas_c.npz > $B/kas_c.txt
python3 son_gemici.py $B/kas_c.npz $B/gemici.npz > $B/gemici.txt
python3 son_gemi_cag.py $B/k12.npz $B/n_k12.npz $B/gemici.npz $B/gcag.npz > $B/gcag.txt
for k in 0 1 2; do GEMI=$B/gcag.npz python3 son_bedel.py $B/fazk.npz $B/bg_$k.npz $k/3 > /dev/null & done; wait
GYIL=2000 BEDEL2=$B/bg_ python3 son_kasaba.py $B/fazk.npz $B/bb_ $B/kas_g.npz > $B/kas_g.txt &
COL= ACIK=$B/gcag.npz python3 son_maden.py $B/k12.npz $B/n_k12.npz $B/md_g.npz > $B/md_g.txt & wait
GEMI=$B/gcag.npz python3 son_yol.py $B/kas_g.npz $B/yol_g.npz > $B/yol_g.txt
GEMI=$B/gcag.npz python3 son_kasaba_olc.py $B/fazk.npz $B/kas_g.npz $B/yol_g.npz > $B/olc_g.txt
